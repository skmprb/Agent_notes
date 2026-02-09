"""
Chapter 21: Exploration and Discovery - CrewAI Implementation
Minimal examples using CrewAI for collaborative research discovery.
"""

from crewai import Agent, Task, Crew, Process
from typing import List, Dict

# ============================================================================
# Example 1: Research Discovery Crew
# ============================================================================

# Define specialized research agents
hypothesis_generator = Agent(
    role='Hypothesis Generator',
    goal='Generate novel, testable hypotheses for research problems',
    backstory="""You are a creative scientific thinker with expertise in 
    generating innovative hypotheses. You excel at connecting disparate ideas 
    and proposing novel research directions.""",
    verbose=True,
    allow_delegation=False
)

critical_reviewer = Agent(
    role='Critical Reviewer',
    goal='Rigorously evaluate hypotheses for validity, novelty, and feasibility',
    backstory="""You are a rigorous peer reviewer with high standards. 
    You critically assess research proposals, identifying strengths, 
    weaknesses, and potential issues.""",
    verbose=True,
    allow_delegation=False
)

experiment_designer = Agent(
    role='Experiment Designer',
    goal='Design practical experiments to test hypotheses',
    backstory="""You are an experienced experimental scientist who designs 
    robust, feasible experiments. You consider practical constraints and 
    ensure experiments can produce meaningful results.""",
    verbose=True,
    allow_delegation=False
)

# Define discovery tasks
generate_hypotheses_task = Task(
    description="""Generate 5 novel hypotheses for: {research_goal}
    
    Each hypothesis should be:
    - Specific and concrete
    - Testable through experimentation
    - Novel (not obvious from existing literature)
    - Scientifically sound
    
    Provide brief rationale for each hypothesis.""",
    agent=hypothesis_generator,
    expected_output='List of 5 hypotheses with rationales'
)

review_hypotheses_task = Task(
    description="""Critically evaluate the generated hypotheses.
    
    For each hypothesis, assess:
    - Novelty: Is it truly new?
    - Feasibility: Can it be tested?
    - Impact: What's the potential significance?
    - Clarity: Is it well-defined?
    
    Rank hypotheses and identify the top 2.""",
    agent=critical_reviewer,
    expected_output='Evaluation report with rankings'
)

design_experiments_task = Task(
    description="""Design detailed experiments for the top 2 hypotheses.
    
    For each experiment, specify:
    - Methodology and approach
    - Required resources and timeline
    - Expected outcomes and metrics
    - Potential challenges and mitigations
    
    Ensure experiments are practical and feasible.""",
    agent=experiment_designer,
    expected_output='Detailed experimental protocols'
)

# Create discovery crew
discovery_crew = Crew(
    agents=[hypothesis_generator, critical_reviewer, experiment_designer],
    tasks=[generate_hypotheses_task, review_hypotheses_task, design_experiments_task],
    process=Process.sequential,
    verbose=True
)

# Usage
result = discovery_crew.kickoff(inputs={
    'research_goal': 'Novel approaches to Alzheimer\'s disease treatment'
})

print("\n" + "="*60)
print("DISCOVERY RESULTS")
print("="*60)
print(result)


# ============================================================================
# Example 2: Iterative Refinement Crew
# ============================================================================

literature_analyst = Agent(
    role='Literature Analyst',
    goal='Analyze existing research and identify gaps',
    backstory="""You are an expert at synthesizing large volumes of 
    scientific literature. You identify trends, gaps, and opportunities 
    for novel research.""",
    verbose=True,
    allow_delegation=False
)

hypothesis_evolver = Agent(
    role='Hypothesis Evolver',
    goal='Refine and improve hypotheses through iteration',
    backstory="""You excel at taking initial ideas and evolving them into 
    stronger, more refined hypotheses. You incorporate feedback and 
    continuously improve proposals.""",
    verbose=True,
    allow_delegation=False
)

novelty_assessor = Agent(
    role='Novelty Assessor',
    goal='Assess the novelty and originality of research directions',
    backstory="""You have comprehensive knowledge of existing research and 
    can accurately assess whether ideas are truly novel or incremental 
    improvements.""",
    verbose=True,
    allow_delegation=False
)

# Define iterative tasks
analyze_literature_task = Task(
    description="""Analyze the current state of research on: {topic}
    
    Identify:
    - Key findings and established knowledge
    - Current limitations and challenges
    - Unexplored areas and research gaps
    - Emerging trends and opportunities""",
    agent=literature_analyst,
    expected_output='Literature analysis with identified gaps'
)

generate_initial_hypotheses_task = Task(
    description="""Based on the literature analysis, generate 3 initial 
    hypotheses that address identified gaps.
    
    Focus on unexplored areas with high potential impact.""",
    agent=hypothesis_evolver,
    expected_output='3 initial hypotheses'
)

assess_novelty_task = Task(
    description="""Assess the novelty of each hypothesis.
    
    For each, determine:
    - Similarity to existing work
    - Degree of innovation
    - Potential for breakthrough discovery
    
    Provide novelty scores (0-10) and recommendations.""",
    agent=novelty_assessor,
    expected_output='Novelty assessment with scores'
)

refine_hypotheses_task = Task(
    description="""Refine the hypotheses based on novelty assessment.
    
    For hypotheses with low novelty scores, evolve them to be more novel.
    For high-scoring hypotheses, further strengthen and clarify them.
    
    Produce final refined hypotheses.""",
    agent=hypothesis_evolver,
    expected_output='Refined hypotheses with improvements'
)

# Create iterative crew
iterative_crew = Crew(
    agents=[literature_analyst, hypothesis_evolver, novelty_assessor],
    tasks=[
        analyze_literature_task,
        generate_initial_hypotheses_task,
        assess_novelty_task,
        refine_hypotheses_task
    ],
    process=Process.sequential,
    verbose=True
)

# Usage
result = iterative_crew.kickoff(inputs={
    'topic': 'Quantum machine learning algorithms'
})


# ============================================================================
# Example 3: Parallel Exploration Crew
# ============================================================================

domain_explorer_1 = Agent(
    role='Biological Systems Explorer',
    goal='Explore biological approaches to the research problem',
    backstory="""You specialize in biological systems and bio-inspired 
    approaches. You explore how biological principles can be applied to 
    solve problems.""",
    verbose=True,
    allow_delegation=False
)

domain_explorer_2 = Agent(
    role='Computational Methods Explorer',
    goal='Explore computational and algorithmic approaches',
    backstory="""You specialize in computational methods, algorithms, and 
    mathematical approaches. You explore how computational techniques can 
    address research challenges.""",
    verbose=True,
    allow_delegation=False
)

domain_explorer_3 = Agent(
    role='Materials Science Explorer',
    goal='Explore materials-based solutions',
    backstory="""You specialize in materials science and engineering. 
    You explore how novel materials and material properties can solve 
    research problems.""",
    verbose=True,
    allow_delegation=False
)

synthesis_agent = Agent(
    role='Cross-Domain Synthesizer',
    goal='Synthesize insights from multiple domains into unified approaches',
    backstory="""You excel at connecting ideas across domains. You identify 
    synergies and create innovative solutions by combining approaches from 
    different fields.""",
    verbose=True,
    allow_delegation=False
)

# Define parallel exploration tasks
bio_exploration_task = Task(
    description="""Explore biological approaches to: {challenge}
    
    Consider:
    - Bio-inspired algorithms
    - Biological mechanisms and processes
    - Evolutionary principles
    - Natural systems and adaptation""",
    agent=domain_explorer_1,
    expected_output='Biological approaches and insights'
)

computational_exploration_task = Task(
    description="""Explore computational approaches to: {challenge}
    
    Consider:
    - Novel algorithms and data structures
    - Machine learning techniques
    - Optimization methods
    - Distributed computing approaches""",
    agent=domain_explorer_2,
    expected_output='Computational approaches and insights'
)

materials_exploration_task = Task(
    description="""Explore materials-based approaches to: {challenge}
    
    Consider:
    - Novel materials and composites
    - Nanomaterials and nanostructures
    - Smart materials and metamaterials
    - Material properties and behaviors""",
    agent=domain_explorer_3,
    expected_output='Materials-based approaches and insights'
)

synthesis_task = Task(
    description="""Synthesize insights from all domain explorations.
    
    Create 3 innovative approaches that:
    - Combine ideas from multiple domains
    - Leverage synergies between approaches
    - Offer novel solutions to the challenge
    
    Explain how each synthesis creates new possibilities.""",
    agent=synthesis_agent,
    expected_output='3 synthesized cross-domain approaches'
)

# Create parallel exploration crew
parallel_crew = Crew(
    agents=[domain_explorer_1, domain_explorer_2, domain_explorer_3, synthesis_agent],
    tasks=[
        bio_exploration_task,
        computational_exploration_task,
        materials_exploration_task,
        synthesis_task
    ],
    process=Process.sequential,  # Could use parallel for first 3 tasks
    verbose=True
)

# Usage
result = parallel_crew.kickoff(inputs={
    'challenge': 'Energy-efficient computing at scale'
})


# ============================================================================
# Example 4: Safety-Aware Discovery Crew
# ============================================================================

idea_generator = Agent(
    role='Idea Generator',
    goal='Generate creative research ideas and hypotheses',
    backstory="""You are highly creative and generate diverse research ideas. 
    You think outside the box and propose unconventional approaches.""",
    verbose=True,
    allow_delegation=False
)

safety_evaluator = Agent(
    role='Safety Evaluator',
    goal='Assess safety and ethical implications of research directions',
    backstory="""You are an expert in research ethics and safety. You identify 
    potential risks, dual-use concerns, and ethical issues in research 
    proposals.""",
    verbose=True,
    allow_delegation=False
)

risk_mitigator = Agent(
    role='Risk Mitigator',
    goal='Develop strategies to mitigate identified risks',
    backstory="""You specialize in risk management and mitigation. You develop 
    practical strategies to address safety concerns while preserving research 
    value.""",
    verbose=True,
    allow_delegation=False
)

# Define safety-aware tasks
generate_ideas_task = Task(
    description="""Generate 5 innovative research ideas for: {research_area}
    
    Be creative and explore diverse approaches.""",
    agent=idea_generator,
    expected_output='5 research ideas'
)

evaluate_safety_task = Task(
    description="""Evaluate the safety and ethical implications of each idea.
    
    Assess:
    - Potential risks and hazards
    - Dual-use concerns
    - Ethical considerations
    - Societal impact
    
    Flag any high-risk ideas and explain concerns.""",
    agent=safety_evaluator,
    expected_output='Safety evaluation report'
)

mitigate_risks_task = Task(
    description="""For ideas with identified risks, develop mitigation strategies.
    
    Propose:
    - Safety protocols and safeguards
    - Ethical guidelines and oversight
    - Risk reduction measures
    - Alternative approaches if needed
    
    Ensure research can proceed safely.""",
    agent=risk_mitigator,
    expected_output='Risk mitigation strategies'
)

# Create safety-aware crew
safety_crew = Crew(
    agents=[idea_generator, safety_evaluator, risk_mitigator],
    tasks=[generate_ideas_task, evaluate_safety_task, mitigate_risks_task],
    process=Process.sequential,
    verbose=True
)

# Usage
result = safety_crew.kickoff(inputs={
    'research_area': 'Autonomous AI systems for critical infrastructure'
})


# ============================================================================
# Example 5: Competitive Hypothesis Evaluation
# ============================================================================

hypothesis_proposer_1 = Agent(
    role='Hypothesis Proposer Alpha',
    goal='Propose and defend research hypotheses',
    backstory="""You are a confident researcher who proposes bold hypotheses 
    and defends them with strong arguments.""",
    verbose=True,
    allow_delegation=False
)

hypothesis_proposer_2 = Agent(
    role='Hypothesis Proposer Beta',
    goal='Propose alternative hypotheses and challenge others',
    backstory="""You are a critical thinker who proposes alternative 
    hypotheses and challenges conventional thinking.""",
    verbose=True,
    allow_delegation=False
)

debate_moderator = Agent(
    role='Debate Moderator',
    goal='Facilitate constructive debate and synthesize best ideas',
    backstory="""You are an impartial moderator who facilitates productive 
    debates. You identify strengths in competing ideas and synthesize 
    optimal solutions.""",
    verbose=True,
    allow_delegation=False
)

# Define competitive tasks
propose_hypothesis_1_task = Task(
    description="""Propose your best hypothesis for: {problem}
    
    Provide:
    - Clear hypothesis statement
    - Supporting rationale
    - Expected outcomes
    - Why this is the best approach""",
    agent=hypothesis_proposer_1,
    expected_output='Hypothesis with defense'
)

propose_hypothesis_2_task = Task(
    description="""Propose an alternative hypothesis for: {problem}
    
    Consider the first hypothesis and propose a different approach.
    Explain why your alternative may be superior.""",
    agent=hypothesis_proposer_2,
    expected_output='Alternative hypothesis with comparison'
)

moderate_debate_task = Task(
    description="""Moderate the debate between the two hypotheses.
    
    Analyze:
    - Strengths and weaknesses of each
    - Complementary aspects
    - Potential for synthesis
    
    Recommend the best path forward, which may be:
    - One hypothesis
    - A synthesis of both
    - A hybrid approach""",
    agent=debate_moderator,
    expected_output='Debate analysis and recommendation'
)

# Create competitive crew
competitive_crew = Crew(
    agents=[hypothesis_proposer_1, hypothesis_proposer_2, debate_moderator],
    tasks=[propose_hypothesis_1_task, propose_hypothesis_2_task, moderate_debate_task],
    process=Process.sequential,
    verbose=True
)

# Usage
result = competitive_crew.kickoff(inputs={
    'problem': 'Reducing carbon emissions in transportation'
})


# ============================================================================
# Example 6: Exploration Strategy Adaptation
# ============================================================================

strategy_planner = Agent(
    role='Exploration Strategy Planner',
    goal='Plan optimal exploration strategies based on context',
    backstory="""You are a strategic planner who determines the best 
    exploration approach based on goals, resources, and constraints.""",
    verbose=True,
    allow_delegation=False
)

adaptive_explorer = Agent(
    role='Adaptive Explorer',
    goal='Execute exploration and adapt based on findings',
    backstory="""You are a flexible explorer who adapts your approach based 
    on what you discover. You pivot when needed and double down on 
    promising directions.""",
    verbose=True,
    allow_delegation=False
)

progress_evaluator = Agent(
    role='Progress Evaluator',
    goal='Evaluate exploration progress and recommend adjustments',
    backstory="""You assess exploration progress objectively. You identify 
    when strategies are working or when changes are needed.""",
    verbose=True,
    allow_delegation=False
)

# Define adaptive tasks
plan_strategy_task = Task(
    description="""Plan exploration strategy for: {objective}
    
    Given:
    - Time: {time_constraint}
    - Resources: {resources}
    - Risk tolerance: {risk_tolerance}
    
    Recommend: broad vs. deep, random vs. guided, etc.""",
    agent=strategy_planner,
    expected_output='Exploration strategy plan'
)

execute_exploration_task = Task(
    description="""Execute the planned exploration strategy.
    
    Document:
    - Directions explored
    - Findings and insights
    - Promising leads
    - Dead ends encountered""",
    agent=adaptive_explorer,
    expected_output='Exploration results'
)

evaluate_progress_task = Task(
    description="""Evaluate exploration progress.
    
    Assess:
    - Quality of discoveries
    - Coverage of solution space
    - Efficiency of approach
    - Need for strategy adjustment
    
    Recommend: continue, pivot, or intensify.""",
    agent=progress_evaluator,
    expected_output='Progress evaluation and recommendations'
)

# Create adaptive crew
adaptive_crew = Crew(
    agents=[strategy_planner, adaptive_explorer, progress_evaluator],
    tasks=[plan_strategy_task, execute_exploration_task, evaluate_progress_task],
    process=Process.sequential,
    verbose=True
)

# Usage
result = adaptive_crew.kickoff(inputs={
    'objective': 'Novel architectures for edge AI',
    'time_constraint': '3 months',
    'resources': 'moderate',
    'risk_tolerance': 'high'
})

print("\n" + "="*60)
print("ADAPTIVE EXPLORATION COMPLETE")
print("="*60)
print(result)
