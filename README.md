# Course Instructor Agent

An advanced AI-powered system that automatically generates comprehensive course content using a coordinated multi-agent approach. This system transforms a simple topic or prompt into a complete, well-structured course with curriculum, instructions, practice exercises, and quality assurance.

## 🌟 Key Features

- **Automated Course Generation**: Transforms any topic into a structured course
- **Multi-Agent Architecture**: Utilizes specialized agents for different aspects of course creation
- **Quality Assurance**: Built-in QA system for content validation
- **Interactive Web Interface**: User-friendly Gradio-based UI
- **Iterative Refinement**: Continuous improvement through feedback loops

## 🏗 System Architecture

### 1. Core Components

#### 1.1 Coordinator Agent (`course_coordinator_agent.py`)
- **Primary Role**: Orchestrates the entire course creation workflow
- **Responsibilities**:
  - Manages the sequence of agent interactions
  - Coordinates the flow between different specialized agents
  - Implements feedback loops for quality improvement
  - Makes decisions about when to iterate on specific components
- **Key Methods**:
  - `init_agent()`: Initializes the coordinator with all necessary tools
  - `get_agent()`: Returns the configured agent instance
  - `as_tool()`: Exposes the coordinator as a tool for potential higher-level systems

#### 1.2 Curriculum Designer Agent (`curriculum_designer_agent.py`)
- **Primary Role**: Creates the course curriculum structure
- **Responsibilities**:
  - Defines course objectives and learning outcomes
  - Creates logical module sequences
  - Determines appropriate time allocations
  - Structures content progression
- **Output**: Produces a `Curriculum` object containing the complete course structure

#### 1.3 Instruction Designer Agent (`instruction_designer_agent.py`)
- **Primary Role**: Develops detailed course content and teaching materials
- **Responsibilities**:
  - Creates lesson plans
  - Develops teaching strategies
  - Writes content for each module
  - Designs learning activities
- **Output**: Produces an `Instruction` object containing detailed lesson content

#### 1.4 Practice Designer Agent (`practice_designer_agent.py`)
- **Primary Role**: Creates practice exercises and assessments
- **Responsibilities**:
  - Designs practice problems
  - Creates assignments
  - Develops hands-on activities
  - Crafts assessment criteria
- **Output**: Produces a `Practice` object containing exercises and assessments

#### 1.5 QA Agent (`qa_agent.py`)
- **Primary Role**: Ensures course quality and standards
- **Responsibilities**:
  - Reviews all course components
  - Validates content accuracy
  - Checks pedagogical effectiveness
  - Initiates refinement cycles when needed
- **Output**: Produces a `QualityAssurance` object with evaluation results

### 2. Technical Implementation

#### 2.1 Base Architecture
```python
# Core agent structure
class Agent:
    name: str
    instructions: str
    model: str
    tools: List[Tool]
```

#### 2.2 Data Models
- All components use Pydantic BaseModel for data validation
- Structured data flow between agents
- Type-safe interfaces for agent communication

#### 2.3 Web Interface (`app.py`)
- Built with Gradio for interactive user experience
- Async implementation for responsive UI
- Real-time status updates during course generation
- Modern CSS styling for improved user experience

## 🔄 Workflow Process

1. **Initial Input**
   - User provides course topic or prompt
   - System initializes coordinator agent

2. **Course Generation Cycle**
   ```
   Input → Curriculum Design → Instruction Design → Practice Design → QA Review
   ```

3. **Quality Assurance Loop**
   - QA agent reviews all components
   - If issues found, relevant components are regenerated
   - Process continues until quality standards are met

4. **Feedback Integration**
   - Each agent can trigger refinement cycles
   - Continuous improvement through iterative development
   - Quality metrics guide the refinement process

## 🛠 Technical Requirements

### Dependencies
```
gradio                 # Web interface framework
pydantic              # Data validation
python-dotenv         # Environment configuration
openai                # AI model integration
```

### Environment Setup
1. Create a `.env` file with necessary API keys
2. Install dependencies using `pip install -r requirements.txt`
3. Configure model endpoints if using custom AI models

## 🚀 Getting Started

1. **Installation**
   ```bash
   git clone [repository-url]
   cd course_instructor_agent
   pip install -r requirements.txt
   ```

2. **Configuration**
   ```bash
   # Create .env file with:
   OPENAI_API_KEY=your_api_key
   MODEL_ENDPOINT=your_model_endpoint # if using custom models
   ```

3. **Running the Application**
   ```bash
   python app.py
   ```

## 💡 Usage Examples

1. **Basic Course Generation**
   ```text
   Input: "Create a beginner-friendly Python course for data analysis"
   ```

2. **Specialized Course Design**
   ```text
   Input: "Design a 4-week web development bootcamp with HTML, CSS, and JavaScript"
   ```

3. **Targeted Learning Path**
   ```text
   Input: "How to learn machine learning fundamentals in 6 weeks"
   ```