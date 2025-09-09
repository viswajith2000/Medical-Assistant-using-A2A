# import streamlit as st
# import asyncio
# from groq import Groq
# import json
# from typing import Dict, List, Optional
# from dataclasses import dataclass
# import time

# # Configuration
# @dataclass
# class AgentResponse:
#     agent_name: str
#     content: str
#     confidence: float
#     metadata: Dict = None

# class SymptomCheckerAgent:
#     def __init__(self, groq_client):
#         self.client = groq_client
#         self.name = "Symptom Checker"
        
#     async def analyze_symptoms(self, symptoms: str) -> AgentResponse:
#         """Analyze symptoms and identify possible causes"""
        
#         prompt = f"""
#         You are a medical symptom analysis agent. Analyze the following symptoms and provide:
#         1. Top 3 most likely common conditions (with confidence percentages)
#         2. Key questions to ask for better diagnosis
#         3. Severity assessment (mild/moderate/severe)
#         4. Red flag symptoms present (if any)
        
#         IMPORTANT: Only suggest common, non-serious conditions. Always defer serious conditions to medical professionals.
        
#         Symptoms: {symptoms}
        
#         Respond in JSON format:
#         {{
#             "likely_conditions": [
#                 {{"condition": "Common Cold", "confidence": 70, "reasoning": "..."}},
#                 {{"condition": "Seasonal Allergies", "confidence": 50, "reasoning": "..."}}
#             ],
#             "follow_up_questions": ["Duration of symptoms?", "Any fever?"],
#             "severity": "mild/moderate/severe",
#             "red_flags": ["list any concerning symptoms"],
#             "requires_immediate_attention": false
#         }}
#         """
        
#         try:
#             response = self.client.chat.completions.create(
#                 messages=[{"role": "user", "content": prompt}],
#                 model="meta-llama/llama-4-scout-17b-16e-instruct",
#                 temperature=0.3,
#                 max_tokens=1000
#             )
            
#             content = response.choices[0].message.content
#             # Try to parse JSON, fallback to text if parsing fails
#             try:
#                 analysis = json.loads(content)
#                 return AgentResponse(
#                     agent_name=self.name,
#                     content=content,
#                     confidence=0.8,
#                     metadata=analysis
#                 )
#             except json.JSONDecodeError:
#                 return AgentResponse(
#                     agent_name=self.name,
#                     content=content,
#                     confidence=0.6,
#                     metadata={"raw_response": content}
#                 )
                
#         except Exception as e:
#             return AgentResponse(
#                 agent_name=self.name,
#                 content=f"Error analyzing symptoms: {str(e)}",
#                 confidence=0.0,
#                 metadata={"error": True}
#             )

# class AdviceAgent:
#     def __init__(self, groq_client):
#         self.client = groq_client
#         self.name = "Advice Agent"
        
#     async def generate_advice(self, symptom_analysis: str, symptoms: str) -> AgentResponse:
#         """Generate appropriate medical advice based on symptom analysis"""
        
#         prompt = f"""
#         You are a medical advice agent. Based on the symptom analysis, provide:
#         1. Self-care recommendations (if appropriate)
#         2. When to see a doctor (specific criteria)
#         3. When to seek immediate medical attention
#         4. Lifestyle modifications
#         5. What to monitor
        
#         CRITICAL: Always emphasize this is not a replacement for professional medical advice.
        
#         Original symptoms: {symptoms}
#         Analysis: {symptom_analysis}
        
#         Respond in JSON format:
#         {{
#             "self_care": ["Rest and hydration", "Over-the-counter pain relief"],
#             "see_doctor_if": ["Symptoms persist >7 days", "Fever >101°F"],
#             "seek_immediate_care_if": ["Difficulty breathing", "Chest pain"],
#             "lifestyle_tips": ["Get adequate sleep", "Stay hydrated"],
#             "monitor_for": ["Worsening symptoms", "New symptoms"],
#             "disclaimer": "This advice is not a substitute for professional medical consultation."
#         }}
#         """
        
#         try:
#             response = self.client.chat.completions.create(
#                 messages=[{"role": "user", "content": prompt}],
#                 model="meta-llama/llama-4-scout-17b-16e-instruct",
#                 temperature=0.3,
#                 max_tokens=1000
#             )
            
#             content = response.choices[0].message.content
#             try:
#                 advice = json.loads(content)
#                 return AgentResponse(
#                     agent_name=self.name,
#                     content=content,
#                     confidence=0.85,
#                     metadata=advice
#                 )
#             except json.JSONDecodeError:
#                 return AgentResponse(
#                     agent_name=self.name,
#                     content=content,
#                     confidence=0.6,
#                     metadata={"raw_response": content}
#                 )
                
#         except Exception as e:
#             return AgentResponse(
#                 agent_name=self.name,
#                 content=f"Error generating advice: {str(e)}",
#                 confidence=0.0,
#                 metadata={"error": True}
#             )

# class MedicalCentralAgent:
#     def __init__(self, groq_api_key: str):
#         self.groq_client = Groq(api_key=groq_api_key)
#         self.symptom_checker = SymptomCheckerAgent(self.groq_client)
#         self.advice_agent = AdviceAgent(self.groq_client)
        
#     async def process_medical_query(self, symptoms: str) -> Dict:
#         """Central coordination of medical analysis"""
        
#         st.write("🤖 **Central Agent**: Coordinating medical analysis...")
        
#         # Step 1: Analyze symptoms
#         with st.spinner("🔍 Symptom Checker analyzing..."):
#             symptom_response = await self.symptom_checker.analyze_symptoms(symptoms)
#             st.success(f"✅ {symptom_response.agent_name} completed analysis")
            
#         # Step 2: Generate advice based on analysis
#         with st.spinner("💡 Advice Agent generating recommendations..."):
#             advice_response = await self.advice_agent.generate_advice(
#                 symptom_response.content, symptoms
#             )
#             st.success(f"✅ {advice_response.agent_name} completed recommendations")
        
#         # Step 3: Central coordination and synthesis
#         with st.spinner("🏥 Central Agent synthesizing response..."):
#             final_response = await self._synthesize_response(
#                 symptoms, symptom_response, advice_response
#             )
#             time.sleep(1)  # Brief pause for demo effect
            
#         return {
#             "original_symptoms": symptoms,
#             "symptom_analysis": symptom_response,
#             "advice": advice_response,
#             "final_response": final_response,
#             "agent_coordination": {
#                 "total_agents": 2,
#                 "coordination_successful": True,
#                 "confidence_score": (symptom_response.confidence + advice_response.confidence) / 2
#             }
#         }
    
#     async def _synthesize_response(self, symptoms: str, symptom_response: AgentResponse, 
#                                  advice_response: AgentResponse) -> str:
#         """Synthesize final coordinated response"""
        
#         synthesis_prompt = f"""
#         As the central medical coordinator, synthesize the following agent responses into a cohesive, helpful response:
        
#         User Symptoms: {symptoms}
        
#         Symptom Checker Response: {symptom_response.content}
#         Advice Agent Response: {advice_response.content}
        
#         Create a unified, easy-to-understand response that:
#         1. Summarizes the most likely conditions
#         2. Provides clear next steps
#         3. Emphasizes when to seek medical care
#         4. Includes appropriate disclaimers
        
#         Keep it conversational and reassuring while being medically responsible.
#         """
        
#         try:
#             response = self.groq_client.chat.completions.create(
#                 messages=[{"role": "user", "content": synthesis_prompt}],
#                 model="meta-llama/llama-4-scout-17b-16e-instruct",
#                 temperature=0.4,
#                 max_tokens=800
#             )
            
#             return response.choices[0].message.content
            
#         except Exception as e:
#             return f"Error in synthesis: {str(e)}"

# def main():
#     st.set_page_config(
#         page_title="🏥 Medical Advisor A2A Demo", 
#         page_icon="🏥",
#         layout="wide"
#     )
    
#     st.title("🏥 Medical Advisor - Agent-to-Agent Demo")
#     st.markdown("### Demonstrating A2A Communication: 1 Central Agent + 2 Specialized Agents")
    
#     # Sidebar for API key
#     with st.sidebar:
#         st.header("⚙️ Configuration")
#         groq_api_key = st.text_input("Groq API Key", type="password")
        
#         st.markdown("---")
#         st.markdown("### 🤖 Agent Architecture")
#         st.markdown("**Central Agent**: Coordinates the medical consultation")
#         st.markdown("**Symptom Checker**: Analyzes symptoms and identifies conditions")
#         st.markdown("**Advice Agent**: Provides recommendations and guidance")
        
#         st.markdown("---")
#         st.warning("⚠️ **Medical Disclaimer**: This is a demo system. Always consult healthcare professionals for medical advice.")
    
#     if not groq_api_key:
#         st.warning("Please enter your Groq API key in the sidebar to begin.")
#         return
    
#     # Initialize central agent
#     central_agent = MedicalCentralAgent(groq_api_key)
    
#     # Main interface
#     col1, col2 = st.columns([1, 1])
    
#     with col1:
#         st.subheader("📝 Describe Your Symptoms")
#         symptoms = st.text_area(
#             "Enter your symptoms:",
#             placeholder="e.g., I have a headache, runny nose, and feel tired...",
#             height=120
#         )
        
#         analyze_button = st.button("🔍 Analyze Symptoms", type="primary")
    
#     with col2:
#         st.subheader("💡 Example Symptoms to Try")
#         examples = [
#             "Headache, fatigue, and mild fever for 2 days",
#             "Runny nose, sneezing, and watery eyes during spring",
#             "Sore throat, cough, and body aches",
#             "Nausea, stomach pain, and loss of appetite"
#         ]
        
#         for i, example in enumerate(examples, 1):
#             if st.button(f"Example {i}: {example[:30]}...", key=f"ex_{i}"):
#                 symptoms = example
#                 st.rerun()
    
#     # Process the medical query
#     if analyze_button and symptoms:
#         st.markdown("---")
#         st.subheader("🔄 Agent-to-Agent Communication in Progress")
        
#         # Run the A2A process
#         try:
#             # Use asyncio to run the async function
#             loop = asyncio.new_event_loop()
#             asyncio.set_event_loop(loop)
#             result = loop.run_until_complete(central_agent.process_medical_query(symptoms))
#             loop.close()
            
#             # Display results
#             st.markdown("---")
#             st.subheader("📋 Medical Analysis Results")
            
#             # Show agent responses in tabs
#             tab1, tab2, tab3 = st.tabs(["🔍 Symptom Analysis", "💡 Recommendations", "🏥 Final Assessment"])
            
#             with tab1:
#                 st.markdown("**Agent: Symptom Checker**")
#                 if result["symptom_analysis"].metadata and not result["symptom_analysis"].metadata.get("error"):
#                     try:
#                         analysis = result["symptom_analysis"].metadata
#                         if "likely_conditions" in analysis:
#                             st.markdown("**Most Likely Conditions:**")
#                             for condition in analysis["likely_conditions"]:
#                                 st.write(f"• **{condition['condition']}** ({condition['confidence']}%)")
#                                 st.write(f"  Reasoning: {condition['reasoning']}")
                        
#                         if "severity" in analysis:
#                             st.markdown(f"**Severity Assessment:** {analysis['severity'].title()}")
                            
#                     except:
#                         st.write(result["symptom_analysis"].content)
#                 else:
#                     st.write(result["symptom_analysis"].content)
            
#             with tab2:
#                 st.markdown("**Agent: Advice Agent**")
#                 if result["advice"].metadata and not result["advice"].metadata.get("error"):
#                     try:
#                         advice = result["advice"].metadata
                        
#                         if "self_care" in advice:
#                             st.markdown("**Self-Care Recommendations:**")
#                             for tip in advice["self_care"]:
#                                 st.write(f"• {tip}")
                        
#                         if "see_doctor_if" in advice:
#                             st.markdown("**See a Doctor If:**")
#                             for condition in advice["see_doctor_if"]:
#                                 st.write(f"• {condition}")
                                
#                     except:
#                         st.write(result["advice"].content)
#                 else:
#                     st.write(result["advice"].content)
            
#             with tab3:
#                 st.markdown("**Central Agent Synthesis:**")
#                 st.write(result["final_response"])
                
#                 # Show coordination stats
#                 st.markdown("---")
#                 coord = result["agent_coordination"]
#                 col1, col2, col3 = st.columns(3)
                
#                 with col1:
#                     st.metric("Agents Coordinated", coord["total_agents"])
#                 with col2:
#                     st.metric("Success Rate", "100%" if coord["coordination_successful"] else "Failed")
#                 with col3:
#                     st.metric("Confidence Score", f"{coord['confidence_score']:.0%}")
            
#         except Exception as e:
#             st.error(f"Error processing request: {str(e)}")
    
#     # Footer
#     st.markdown("---")
#     st.markdown("### 🚀 A2A Communication Benefits Demonstrated:")
#     col1, col2, col3 = st.columns(3)
    
#     with col1:
#         st.markdown("**🎯 Specialized Expertise**")
#         st.write("Each agent focuses on its specific domain")
    
#     with col2:
#         st.markdown("**🔄 Coordinated Response**")
#         st.write("Central agent orchestrates the full workflow")
    
#     with col3:
#         st.markdown("**⚡ Parallel Processing**")
#         st.write("Agents work efficiently together")

# if __name__ == "__main__":
#     main()











import streamlit as st
import asyncio
from groq import Groq
import json
import os
from typing import Dict, List, Optional
from dataclasses import dataclass
import time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
@dataclass
class AgentResponse:
    agent_name: str
    content: str
    confidence: float
    metadata: Dict = None
    processing_time: float = 0.0

class SymptomCheckerAgent:
    def __init__(self, groq_client):
        self.client = groq_client
        self.name = "Symptom Checker Agent"
        
    async def analyze_symptoms(self, symptoms: str) -> AgentResponse:
        """Analyze symptoms and identify possible causes"""
        start_time = time.time()
        
        prompt = f"""
        You are a medical symptom analysis agent. Your task is to analyze symptoms and provide structured medical insights.

        Analyze the following symptoms and provide a detailed response in this EXACT JSON format:
        {{
            "agent_status": "Analysis Complete",
            "likely_conditions": [
                {{"condition": "Common Cold", "confidence": 75, "reasoning": "Symptoms align with typical viral upper respiratory infection patterns"}},
                {{"condition": "Seasonal Allergies", "confidence": 45, "reasoning": "Some symptoms could indicate allergic response"}}
            ],
            "follow_up_questions": [
                "How long have you experienced these symptoms?",
                "Have you had any fever?",
                "Are symptoms worse at any particular time of day?"
            ],
            "severity_assessment": "mild",
            "red_flags": [],
            "key_findings": [
                "Symptoms suggest common viral illness",
                "No immediate danger signs detected",
                "Self-limiting condition likely"
            ],
            "agent_confidence": 85
        }}

        Symptoms to analyze: {symptoms}

        IMPORTANT: 
        - Only suggest common, non-serious conditions
        - Always defer serious conditions to medical professionals
        - Respond ONLY with valid JSON, no additional text
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="meta-llama/llama-4-maverick-17b-128e-instruct",
                temperature=0.2,
                max_tokens=1500
            )
            
            processing_time = time.time() - start_time
            content = response.choices[0].message.content.strip()
            
            # Clean the response to extract JSON
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].strip()
            
            try:
                analysis = json.loads(content)
                return AgentResponse(
                    agent_name=self.name,
                    content=content,
                    confidence=analysis.get('agent_confidence', 80) / 100,
                    metadata=analysis,
                    processing_time=processing_time
                )
            except json.JSONDecodeError:
                # Fallback structured response
                fallback_analysis = {
                    "agent_status": "Analysis Complete (Fallback Mode)",
                    "likely_conditions": [
                        {"condition": "Common condition based on symptoms", "confidence": 60, "reasoning": "General symptom pattern analysis"}
                    ],
                    "follow_up_questions": ["Duration of symptoms?", "Severity level?"],
                    "severity_assessment": "moderate",
                    "red_flags": [],
                    "key_findings": [f"Analyzed symptoms: {symptoms}"],
                    "agent_confidence": 60
                }
                
                return AgentResponse(
                    agent_name=self.name,
                    content=json.dumps(fallback_analysis),
                    confidence=0.6,
                    metadata=fallback_analysis,
                    processing_time=processing_time
                )
                
        except Exception as e:
            processing_time = time.time() - start_time
            error_response = {
                "agent_status": "Error in Analysis",
                "error": str(e),
                "likely_conditions": [],
                "follow_up_questions": [],
                "severity_assessment": "unknown",
                "red_flags": ["Unable to analyze symptoms"],
                "key_findings": ["System error occurred"],
                "agent_confidence": 0
            }
            
            return AgentResponse(
                agent_name=self.name,
                content=json.dumps(error_response),
                confidence=0.0,
                metadata=error_response,
                processing_time=processing_time
            )

class AdviceAgent:
    def __init__(self, groq_client):
        self.client = groq_client
        self.name = "Medical Advice Agent"
        
    async def generate_advice(self, symptom_analysis: AgentResponse, symptoms: str) -> AgentResponse:
        """Generate appropriate medical advice based on symptom analysis"""
        start_time = time.time()
        
        analysis_data = symptom_analysis.metadata if symptom_analysis.metadata else {}
        
        prompt = f"""
        You are a medical advice agent. Based on the symptom analysis from the Symptom Checker Agent, provide comprehensive medical guidance.

        Original symptoms: {symptoms}
        Symptom Checker Analysis: {symptom_analysis.content}

        Provide advice in this EXACT JSON format:
        {{
            "agent_status": "Advice Generation Complete",
            "received_from_symptom_checker": "{symptom_analysis.agent_name}",
            "analysis_processed": true,
            "self_care_recommendations": [
                "Get adequate rest and sleep",
                "Stay well hydrated with water and warm fluids",
                "Consider over-the-counter pain relievers if needed"
            ],
            "when_to_see_doctor": [
                "Symptoms persist longer than 7-10 days",
                "Fever exceeds 101°F (38.3°C)",
                "Symptoms significantly worsen"
            ],
            "seek_immediate_care_if": [
                "Difficulty breathing or shortness of breath",
                "Chest pain or pressure",
                "High fever with severe headache"
            ],
            "lifestyle_modifications": [
                "Avoid exposure to others to prevent spread",
                "Maintain good hand hygiene",
                "Get extra rest until symptoms improve"
            ],
            "monitoring_guidelines": [
                "Track temperature if fever is present",
                "Monitor for worsening symptoms",
                "Note any new symptoms that develop"
            ],
            "estimated_recovery_time": "5-7 days for typical viral illness",
            "confidence_in_advice": 90,
            "medical_disclaimer": "This guidance is for informational purposes only and does not replace professional medical consultation."
        }}

        IMPORTANT: Respond ONLY with valid JSON, no additional text.
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="meta-llama/llama-4-scout-17b-16e-instruct",
                temperature=0.2,
                max_tokens=1500
            )
            
            processing_time = time.time() - start_time
            content = response.choices[0].message.content.strip()
            
            # Clean the response to extract JSON
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].strip()
            
            try:
                advice = json.loads(content)
                return AgentResponse(
                    agent_name=self.name,
                    content=content,
                    confidence=advice.get('confidence_in_advice', 85) / 100,
                    metadata=advice,
                    processing_time=processing_time
                )
            except json.JSONDecodeError:
                # Fallback structured response
                fallback_advice = {
                    "agent_status": "Advice Complete (Fallback Mode)",
                    "received_from_symptom_checker": symptom_analysis.agent_name,
                    "analysis_processed": True,
                    "self_care_recommendations": ["Rest", "Stay hydrated", "Monitor symptoms"],
                    "when_to_see_doctor": ["Symptoms worsen", "Persist > 7 days"],
                    "seek_immediate_care_if": ["Difficulty breathing", "Severe symptoms"],
                    "lifestyle_modifications": ["Rest", "Good hygiene"],
                    "monitoring_guidelines": ["Track symptoms", "Note changes"],
                    "estimated_recovery_time": "Variable",
                    "confidence_in_advice": 70,
                    "medical_disclaimer": "Consult healthcare professionals for medical advice."
                }
                
                return AgentResponse(
                    agent_name=self.name,
                    content=json.dumps(fallback_advice),
                    confidence=0.7,
                    metadata=fallback_advice,
                    processing_time=processing_time
                )
                
        except Exception as e:
            processing_time = time.time() - start_time
            error_response = {
                "agent_status": "Error in Advice Generation",
                "error": str(e),
                "received_from_symptom_checker": symptom_analysis.agent_name,
                "analysis_processed": False,
                "self_care_recommendations": [],
                "when_to_see_doctor": ["Consult healthcare provider"],
                "confidence_in_advice": 0
            }
            
            return AgentResponse(
                agent_name=self.name,
                content=json.dumps(error_response),
                confidence=0.0,
                metadata=error_response,
                processing_time=processing_time
            )

class MedicalCentralAgent:
    def __init__(self, groq_api_key: str):
        self.groq_client = Groq(api_key=groq_api_key)
        self.symptom_checker = SymptomCheckerAgent(self.groq_client)
        self.advice_agent = AdviceAgent(self.groq_client)
        self.conversation_log = []
        
    async def process_medical_query(self, symptoms: str) -> Dict:
        """Central coordination of medical analysis with detailed A2A communication display"""
        
        st.markdown("### 🤖 **Central Agent Orchestrating A2A Communication**")
        
        # Initialize conversation log
        self.conversation_log = []
        
        # Step 1: Central Agent receives user input
        self._log_communication("user", "Central Agent", f"User symptoms: {symptoms}")
        st.info("📥 **Central Agent**: Received user symptoms, initiating A2A workflow...")
        
        # Step 2: Send to Symptom Checker Agent
        self._log_communication("Central Agent", "Symptom Checker Agent", "Analyzing symptoms...")
        st.info("➡️ **Central Agent → Symptom Checker Agent**: Sending symptoms for analysis...")
        
        with st.spinner("🔍 Symptom Checker Agent processing..."):
            symptom_response = await self.symptom_checker.analyze_symptoms(symptoms)
            time.sleep(1)  # Demo visibility
            
        # Step 3: Symptom Checker responds back to Central Agent
        status = symptom_response.metadata.get('agent_status', 'Complete') if symptom_response.metadata else 'Complete'
        self._log_communication("Symptom Checker Agent", "Central Agent", f"Analysis {status}")
        st.success(f"⬅️ **Symptom Checker Agent → Central Agent**: {status} (⏱️ {symptom_response.processing_time:.2f}s)")
        
        # Step 4: Central Agent forwards to Advice Agent
        self._log_communication("Central Agent", "Medical Advice Agent", "Generating recommendations based on analysis...")
        st.info("➡️ **Central Agent → Medical Advice Agent**: Forwarding analysis for recommendations...")
        
        with st.spinner("💡 Medical Advice Agent processing..."):
            advice_response = await self.advice_agent.generate_advice(symptom_response, symptoms)
            time.sleep(1)  # Demo visibility
            
        # Step 5: Advice Agent responds back to Central Agent
        advice_status = advice_response.metadata.get('agent_status', 'Complete') if advice_response.metadata else 'Complete'
        self._log_communication("Medical Advice Agent", "Central Agent", f"Recommendations {advice_status}")
        st.success(f"⬅️ **Medical Advice Agent → Central Agent**: {advice_status} (⏱️ {advice_response.processing_time:.2f}s)")
        
        # Step 6: Central Agent synthesizes final response
        st.info("🔄 **Central Agent**: Synthesizing comprehensive medical assessment...")
        
        with st.spinner("🏥 Central Agent generating final assessment..."):
            final_response = await self._synthesize_response(symptoms, symptom_response, advice_response)
            time.sleep(1)
            
        self._log_communication("Central Agent", "user", "Final medical assessment complete")
        st.success("✅ **Central Agent → User**: Complete medical assessment ready")
        
        return {
            "original_symptoms": symptoms,
            "symptom_analysis": symptom_response,
            "advice": advice_response,
            "final_response": final_response,
            "conversation_log": self.conversation_log,
            "agent_coordination": {
                "total_agents": 2,
                "coordination_successful": True,
                "total_processing_time": symptom_response.processing_time + advice_response.processing_time,
                "confidence_score": (symptom_response.confidence + advice_response.confidence) / 2
            }
        }
    
    def _log_communication(self, sender: str, receiver: str, message: str):
        """Log A2A communication for demonstration"""
        self.conversation_log.append({
            "timestamp": time.time(),
            "sender": sender,
            "receiver": receiver,
            "message": message
        })
    
    async def _synthesize_response(self, symptoms: str, symptom_response: AgentResponse, 
                                 advice_response: AgentResponse) -> str:
        """Synthesize final coordinated response"""
        
        synthesis_prompt = f"""
        As the central medical coordinator, create a comprehensive, user-friendly medical assessment by combining the specialized agent responses.
        
        User Symptoms: {symptoms}
        
        Symptom Checker Agent Analysis: {symptom_response.content}
        Medical Advice Agent Recommendations: {advice_response.content}
        
        Create a unified response that:
        1. Summarizes the key findings from both agents
        2. Provides clear, actionable guidance
        3. Maintains appropriate medical disclaimers
        4. Uses a warm, reassuring tone
        
        Format as a clear, conversational medical summary (not JSON).
        """
        
        try:
            response = self.groq_client.chat.completions.create(
                messages=[{"role": "user", "content": synthesis_prompt}],
                model="meta-llama/llama-4-scout-17b-16e-instruct",
                temperature=0.3,
                max_tokens=1200
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Central Agent Synthesis: Based on the analysis from both specialized agents, here's your comprehensive medical assessment for the symptoms: {symptoms}. Please consult with a healthcare professional for proper medical advice. (Synthesis error: {str(e)})"

def main():
    st.set_page_config(
        page_title="🏥 Medical Advisor A2A Demo", 
        page_icon="🏥",
        layout="wide"
    )
    
    st.title("🏥 Medical Advisor - Agent-to-Agent Communication Demo")
    st.markdown("### Demonstrating A2A Architecture: Central Agent + 2 Specialized Sub-Agents")
    
    # Get API key from environment
    groq_api_key = os.getenv("GROQ_API_KEY")
    
    if not groq_api_key:
        st.error("❌ **GROQ_API_KEY not found in environment variables.**")
        st.markdown("**Setup Instructions:**")
        st.code("""
# Create .env file in your project directory:
GROQ_API_KEY=your_groq_api_key_here

# Or set environment variable:
export GROQ_API_KEY=your_groq_api_key_here
        """)
        st.markdown("Get your API key from: https://console.groq.com/")
        return
    
    # Sidebar information
    with st.sidebar:
        st.header("🤖 Agent Architecture")
        st.markdown("**🏥 Central Agent**")
        st.markdown("• Orchestrates the workflow")
        st.markdown("• Coordinates between agents")
        st.markdown("• Synthesizes final response")
        
        st.markdown("**🔍 Symptom Checker Agent**")
        st.markdown("• Analyzes medical symptoms")
        st.markdown("• Identifies likely conditions")
        st.markdown("• Assesses severity")
        
        st.markdown("**💡 Medical Advice Agent**")  
        st.markdown("• Generates recommendations")
        st.markdown("• Provides care guidelines")
        st.markdown("• Determines urgency level")
        
        # st.markdown("---")
        # st.markdown("**🔧 Model Configuration**")
        # st.code("meta-llama/llama-4-scout-17b-16e-instruct")
        
        st.markdown("---")
        st.warning("⚠️ **Disclaimer**: Demo system only. Always consult healthcare professionals.")
    
    # Initialize central agent
    central_agent = MedicalCentralAgent(groq_api_key)
    
    # Main interface
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Describe Your Symptoms")
        symptoms = st.text_area(
            "Enter your symptoms:",
            placeholder="e.g., I have a headache, runny nose, and feel tired for 2 days...",
            height=120
        )
        
        analyze_button = st.button("🔍 Start A2A Medical Analysis", type="primary")
    
    # with col2:
    #     st.subheader("💡 Example Symptoms")
    #     examples = [
    #         "Headache, fatigue, and mild fever for 2 days",
    #         "Runny nose, sneezing, and watery eyes during spring season", 
    #         "Sore throat, dry cough, and body aches since yesterday",
    #         "Nausea, stomach pain, and loss of appetite this morning"
    #     ]
        
    #     for i, example in enumerate(examples, 1):
    #         if st.button(f"📋 Example {i}", key=f"ex_{i}"):
    #             st.session_state.selected_symptoms = example
    #             st.rerun()
    
    # Handle example selection
    if 'selected_symptoms' in st.session_state:
        symptoms = st.session_state.selected_symptoms
        del st.session_state.selected_symptoms
        st.rerun()
    
    # Process the medical query
    if analyze_button and symptoms:
        st.markdown("---")
        
        # Run the A2A process
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            result = loop.run_until_complete(central_agent.process_medical_query(symptoms))
            loop.close()
            
            # Display A2A Communication Flow
            st.markdown("---")
            st.subheader("📊 Agent Communication Results")
            
            # Agent response tabs with detailed information
            tab1, tab2, tab3 = st.tabs(["🔍 Symptom Analysis", "💡 Medical Recommendations", "🏥 Final Assessment"])
            
            with tab1:
                st.markdown(f"### **Agent: {result['symptom_analysis'].agent_name}**")
                
                if result["symptom_analysis"].metadata:
                    analysis = result["symptom_analysis"].metadata
                    
                    # Agent Status
                    status = analysis.get('agent_status', 'Analysis Complete')
                    st.success(f"**Status:** {status}")
                    
                    # Processing time
                    st.info(f"**Processing Time:** {result['symptom_analysis'].processing_time:.2f} seconds")
                    
                    # Likely Conditions
                    if 'likely_conditions' in analysis and analysis['likely_conditions']:
                        st.markdown("#### 🎯 **Most Likely Conditions:**")
                        for condition in analysis['likely_conditions']:
                            confidence = condition.get('confidence', 0)
                            st.write(f"**• {condition.get('condition', 'Unknown')}** - {confidence}% confidence")
                            if 'reasoning' in condition:
                                st.write(f"   *Reasoning: {condition['reasoning']}*")
                    
                    # Key Findings
                    if 'key_findings' in analysis and analysis['key_findings']:
                        st.markdown("#### 🔍 **Key Findings:**")
                        for finding in analysis['key_findings']:
                            st.write(f"• {finding}")
                    
                    # Severity Assessment
                    if 'severity_assessment' in analysis:
                        severity = analysis['severity_assessment'].title()
                        if severity.lower() == 'mild':
                            st.success(f"**Severity Level:** {severity}")
                        elif severity.lower() == 'moderate':
                            st.warning(f"**Severity Level:** {severity}")
                        else:
                            st.error(f"**Severity Level:** {severity}")
                    
                    # Follow-up Questions
                    if 'follow_up_questions' in analysis and analysis['follow_up_questions']:
                        st.markdown("#### ❓ **Follow-up Questions:**")
                        for question in analysis['follow_up_questions']:
                            st.write(f"• {question}")
                            
                    # Agent Confidence
                    confidence = analysis.get('agent_confidence', 0)
                    st.metric("Agent Confidence", f"{confidence}%")
                    
                else:
                    st.write("Raw response from Symptom Checker Agent:")
                    st.write(result["symptom_analysis"].content)
            
            with tab2:
                st.markdown(f"### **Agent: {result['advice'].agent_name}**")
                
                if result["advice"].metadata:
                    advice = result["advice"].metadata
                    
                    # Agent Status
                    status = advice.get('agent_status', 'Recommendations Complete')
                    st.success(f"**Status:** {status}")
                    
                    # Processing time  
                    st.info(f"**Processing Time:** {result['advice'].processing_time:.2f} seconds")
                    
                    # Show data received from previous agent
                    if 'received_from_symptom_checker' in advice:
                        st.info(f"**📥 Received Analysis From:** {advice['received_from_symptom_checker']}")
                    
                    # Self-care recommendations
                    if 'self_care_recommendations' in advice and advice['self_care_recommendations']:
                        st.markdown("#### 🏠 **Self-Care Recommendations:**")
                        for rec in advice['self_care_recommendations']:
                            st.write(f"• {rec}")
                    
                    # When to see doctor
                    if 'when_to_see_doctor' in advice and advice['when_to_see_doctor']:
                        st.markdown("#### 👨‍⚕️ **See a Doctor If:**")
                        for condition in advice['when_to_see_doctor']:
                            st.warning(f"• {condition}")
                    
                    # Immediate care
                    if 'seek_immediate_care_if' in advice and advice['seek_immediate_care_if']:
                        st.markdown("#### 🚨 **Seek Immediate Care If:**")
                        for emergency in advice['seek_immediate_care_if']:
                            st.error(f"• {emergency}")
                    
                    # Lifestyle modifications
                    if 'lifestyle_modifications' in advice and advice['lifestyle_modifications']:
                        st.markdown("#### 🌱 **Lifestyle Modifications:**")
                        for mod in advice['lifestyle_modifications']:
                            st.write(f"• {mod}")
                    
                    # Monitoring guidelines
                    if 'monitoring_guidelines' in advice and advice['monitoring_guidelines']:
                        st.markdown("#### 📊 **What to Monitor:**")
                        for guideline in advice['monitoring_guidelines']:
                            st.write(f"• {guideline}")
                    
                    # Recovery time
                    if 'estimated_recovery_time' in advice:
                        st.info(f"**Estimated Recovery Time:** {advice['estimated_recovery_time']}")
                    
                    # Agent confidence
                    confidence = advice.get('confidence_in_advice', 0)
                    st.metric("Advice Confidence", f"{confidence}%")
                    
                else:
                    st.write("Raw response from Medical Advice Agent:")
                    st.write(result["advice"].content)
            
            with tab3:
                st.markdown("### **🏥 Central Agent - Comprehensive Assessment**")
                st.markdown("*Synthesized from both specialized agent responses*")
                
                st.write(result["final_response"])
                
                # Show coordination statistics
                st.markdown("---")
                st.markdown("#### 📈 **A2A Coordination Statistics**")
                
                coord = result["agent_coordination"]
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Agents Coordinated", coord["total_agents"])
                with col2:
                    st.metric("Coordination Status", "✅ Success" if coord["coordination_successful"] else "❌ Failed")
                with col3:
                    st.metric("Total Processing Time", f"{coord['total_processing_time']:.2f}s")
                with col4:
                    st.metric("Overall Confidence", f"{coord['confidence_score']:.0%}")
                
                # A2A Communication Log
                # if result.get("conversation_log"):
                #     st.markdown("#### 🔄 **A2A Communication Log**")
                #     for i, log in enumerate(result["conversation_log"], 1):
                #         st.write(f"**{i}.** {log['sender']} → {log['receiver']}: {log['message']}")
            
        except Exception as e:
            st.error(f"❌ **Error in A2A Communication:** {str(e)}")
            st.markdown("**Troubleshooting:**")
            st.write("• Check your GROQ_API_KEY in .env file")
            st.write("• Ensure stable internet connection")
            st.write("• Try with simpler symptom description")
    
    # # Footer
    # st.markdown("---")
    # st.markdown("### 🚀 **A2A Communication Benefits Demonstrated:**")
    
    # col1, col2, col3 = st.columns(3)
    
    # with col1:
    #     st.markdown("**🎯 Specialized Expertise**")
    #     st.write("Each agent excels in its domain")
    #     st.write("• Symptom analysis")
    #     st.write("• Medical recommendations")
    
    # with col2:
    #     st.markdown("**🔄 Coordinated Workflow**")
    #     st.write("Central agent orchestrates process")
    #     st.write("• Sequential processing")
    #     st.write("• Data flow management")
    
    # with col3:
    #     st.markdown("**⚡ Efficient Communication**")
    #     st.write("Agents work together seamlessly")
    #     st.write("• Real-time coordination")
    #     st.write("• Comprehensive results")

if __name__ == "__main__":
    main()
