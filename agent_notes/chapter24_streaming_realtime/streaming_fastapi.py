"""
Chapter 24: Streaming & Real-Time Patterns - FastAPI/OpenAI Implementation
Minimal examples using FastAPI for SSE and OpenAI for streaming.
"""

from fastapi import FastAPI, WebSocket
from fastapi.responses import StreamingResponse
from openai import AsyncOpenAI
import asyncio
import json

app = FastAPI()
client = AsyncOpenAI()

# ============================================================================
# Example 1: Server-Sent Events (SSE) Endpoint
# ============================================================================

async def event_generator():
    """Generate server-sent events."""
    for i in range(10):
        yield f"data: {json.dumps({'count': i, 'message': f'Event {i}'})}\n\n"
        await asyncio.sleep(1)

@app.get("/events")
async def stream_events():
    """SSE endpoint for real-time events."""
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream"
    )


# ============================================================================
# Example 2: Streaming LLM Response
# ============================================================================

async def stream_llm_response(prompt: str):
    """Stream response from OpenAI."""
    stream = await client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        stream=True
    )
    
    async for chunk in stream:
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content

@app.get("/stream-chat")
async def stream_chat(prompt: str):
    """Stream chat response."""
    return StreamingResponse(
        stream_llm_response(prompt),
        media_type="text/plain"
    )


# ============================================================================
# Example 3: WebSocket Chat Endpoint
# ============================================================================

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket endpoint for real-time chat."""
    await websocket.accept()
    
    try:
        while True:
            # Receive message from client
            message = await websocket.receive_text()
            
            # Stream response back
            stream = await client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": message}],
                stream=True
            )
            
            async for chunk in stream:
                if chunk.choices[0].delta.content:
                    await websocket.send_text(chunk.choices[0].delta.content)
            
            # Send end marker
            await websocket.send_text("[DONE]")
            
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()


# ============================================================================
# Example 4: Progress Streaming
# ============================================================================

async def process_with_progress(task_id: str):
    """Simulate long-running task with progress updates."""
    steps = ["Initializing", "Processing", "Analyzing", "Finalizing", "Complete"]
    
    for i, step in enumerate(steps):
        progress = {
            "task_id": task_id,
            "step": step,
            "progress": (i + 1) / len(steps) * 100,
            "status": "running" if i < len(steps) - 1 else "complete"
        }
        yield f"data: {json.dumps(progress)}\n\n"
        await asyncio.sleep(1)

@app.get("/progress/{task_id}")
async def stream_progress(task_id: str):
    """Stream progress updates."""
    return StreamingResponse(
        process_with_progress(task_id),
        media_type="text/event-stream"
    )


# ============================================================================
# Example 5: Multi-Agent Streaming
# ============================================================================

async def multi_agent_stream(query: str):
    """Stream responses from multiple agents."""
    agents = [
        {"name": "Researcher", "prompt": f"Research: {query}"},
        {"name": "Analyst", "prompt": f"Analyze: {query}"},
        {"name": "Summarizer", "prompt": f"Summarize: {query}"}
    ]
    
    for agent in agents:
        yield f"data: {json.dumps({'agent': agent['name'], 'status': 'starting'})}\n\n"
        
        stream = await client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": agent['prompt']}],
            stream=True,
            max_tokens=100
        )
        
        response = ""
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                token = chunk.choices[0].delta.content
                response += token
                yield f"data: {json.dumps({'agent': agent['name'], 'token': token})}\n\n"
        
        yield f"data: {json.dumps({'agent': agent['name'], 'status': 'complete', 'response': response})}\n\n"

@app.get("/multi-agent")
async def stream_multi_agent(query: str):
    """Stream multi-agent responses."""
    return StreamingResponse(
        multi_agent_stream(query),
        media_type="text/event-stream"
    )


# ============================================================================
# Example 6: Real-Time Metrics Stream
# ============================================================================

class MetricsCollector:
    """Collect and stream metrics."""
    
    def __init__(self):
        self.metrics = {
            "requests": 0,
            "tokens": 0,
            "latency": []
        }
    
    async def stream_metrics(self):
        """Stream current metrics."""
        while True:
            yield f"data: {json.dumps(self.metrics)}\n\n"
            await asyncio.sleep(2)

metrics = MetricsCollector()

@app.get("/metrics")
async def stream_metrics():
    """Stream real-time metrics."""
    return StreamingResponse(
        metrics.stream_metrics(),
        media_type="text/event-stream"
    )


# ============================================================================
# Example 7: Streaming with Cancellation
# ============================================================================

active_streams = {}

async def cancellable_stream(stream_id: str, prompt: str):
    """Stream that can be cancelled."""
    try:
        stream = await client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            stream=True
        )
        
        async for chunk in stream:
            if stream_id not in active_streams:
                break  # Stream was cancelled
            
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    finally:
        active_streams.pop(stream_id, None)

@app.get("/stream/{stream_id}")
async def start_stream(stream_id: str, prompt: str):
    """Start cancellable stream."""
    active_streams[stream_id] = True
    return StreamingResponse(
        cancellable_stream(stream_id, prompt),
        media_type="text/plain"
    )

@app.delete("/stream/{stream_id}")
async def cancel_stream(stream_id: str):
    """Cancel active stream."""
    active_streams.pop(stream_id, None)
    return {"status": "cancelled"}


# ============================================================================
# Example 8: Batch Streaming
# ============================================================================

async def batch_stream(prompts: list):
    """Stream responses for multiple prompts."""
    for i, prompt in enumerate(prompts):
        yield f"data: {json.dumps({'index': i, 'status': 'starting'})}\n\n"
        
        stream = await client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            stream=True,
            max_tokens=50
        )
        
        response = ""
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                response += chunk.choices[0].delta.content
        
        yield f"data: {json.dumps({'index': i, 'response': response})}\n\n"

@app.post("/batch-stream")
async def stream_batch(prompts: list):
    """Stream batch processing results."""
    return StreamingResponse(
        batch_stream(prompts),
        media_type="text/event-stream"
    )


# ============================================================================
# Example 9: Heartbeat Stream
# ============================================================================

async def heartbeat_stream():
    """Stream with periodic heartbeats."""
    last_heartbeat = asyncio.get_event_loop().time()
    
    while True:
        current_time = asyncio.get_event_loop().time()
        
        if current_time - last_heartbeat >= 15:
            yield f": heartbeat\n\n"
            last_heartbeat = current_time
        
        # Actual data
        yield f"data: {json.dumps({'timestamp': current_time})}\n\n"
        await asyncio.sleep(5)

@app.get("/heartbeat")
async def stream_with_heartbeat():
    """Stream with heartbeat to keep connection alive."""
    return StreamingResponse(
        heartbeat_stream(),
        media_type="text/event-stream"
    )


# ============================================================================
# Example 10: Adaptive Streaming
# ============================================================================

async def adaptive_stream(prompt: str, quality: str = "balanced"):
    """Stream with adaptive quality settings."""
    # Adjust parameters based on quality
    settings = {
        "fast": {"max_tokens": 50, "temperature": 0.7},
        "balanced": {"max_tokens": 150, "temperature": 0.5},
        "quality": {"max_tokens": 500, "temperature": 0.3}
    }
    
    config = settings.get(quality, settings["balanced"])
    
    stream = await client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        stream=True,
        **config
    )
    
    async for chunk in stream:
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content

@app.get("/adaptive-stream")
async def stream_adaptive(prompt: str, quality: str = "balanced"):
    """Stream with adaptive quality."""
    return StreamingResponse(
        adaptive_stream(prompt, quality),
        media_type="text/plain"
    )


# Run with: uvicorn streaming_fastapi:app --reload
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
