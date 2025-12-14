import google.generativeai as genai
import os
import json

class RefinementAgent:
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            print("  [Refinement] Error: GOOGLE_API_KEY not found.")
            
        genai.configure(api_key=self.api_key)
        # Using a model with good reasoning (Flash for speed/cost, Pro for quality if verified)
        # For V2 Beta, we stick to Flash but perform "Chain of Thought" prompt.
        self.model = genai.GenerativeModel('gemini-1.5-flash') 

    def refine_code(self, file_path, current_content, feedback, original_plan):
        """
        Takes specific file content and dev feedback, updates the code.
        Returns: (plan_summary, new_code_content)
        """
        prompt = f"""
        You are an Expert Senior Software Engineer.
        Your goal is to REFINE existing code based on Developer Feedback.

        CONTEXT:
        We are working on file: {file_path}
        
        ORIGINAL GOAL:
        {original_plan}

        CURRENT CODE CONTENT:
        ```
        {current_content}
        ```

        DEVELOPER FEEDBACK (CRITIQUE):
        "{feedback}"

        INSTRUCTION:
        1. Analyze the feedback.
        2. Create a **Detailed Refinement Plan** (bullet points) explaining exactly what files and lines you will modify.
        3. Modify the CURRENT CODE to address the feedback.
        4. Return the result in this specific format:

        ---PLAN---
        - Step 1: [Detail]
        - Step 2: [Detail]
        ---CODE---
        ```<language>
        <full updated code>
        ```
        """
        
        try:
            print(f"  [Refinement] Thinking... (Feedback: {feedback[:50]}...)")
            response = self.model.generate_content(prompt)
            return self._extract_plan_and_code(response.text)
        except Exception as e:
            print(f"  [Refinement] Error: {e}")
            return None, None

    def _extract_plan_and_code(self, text):
        plan = "Applied feedback improvements."
        code = text
        
        if "---PLAN---" in text and "---CODE---" in text:
            parts = text.split("---CODE---")
            plan_part = parts[0].replace("---PLAN---", "").strip()
            code_part = parts[1].strip()
            plan = plan_part
            code = code_part
            
        # Extract code block
        if "```" in code:
            parts = code.split("```")
            if len(parts) >= 3:
                code_block = parts[1]
                if "\n" in code_block:
                    return plan, code_block.split("\n", 1)[1]
                return plan, code_block
            return plan, parts[1] # Fallback if single block
            
        return plan, code

