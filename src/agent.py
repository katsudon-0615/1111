import os
import re
from openai import OpenAI

class LLMAgent:
    """
    An agent that uses an LLM to make decisions in a game.
    """
    def __init__(self, model: str = "gpt-4o"):
        """
        Initializes the LLM agent.

        Args:
            model: The name of the LLM model to use (e.g., "gpt-4o", "gpt-3.5-turbo").

        Raises:
            ValueError: If the OPENAI_API_KEY environment variable is not set.
        """
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable not set.")

        self.client = OpenAI(api_key=api_key)
        self.model = model

    def create_dictator_prompt(self, total_endowment: int) -> str:
        """
        Creates the prompt for the dictator role in the Dictator Game.
        """
        prompt = f"""
あなたは「独裁者ゲーム」の参加者です。
あなたは独裁者として、{total_endowment}円を持っています。
あなたは、この金額のうち、いくらを匿名の「受け手」に分け与えるかを決定しなければなりません。
あなたは好きな金額（0円から{total_endowment}円まで）を分け与えることができます。残りはあなたのものになります。
受け手はこの決定に対して何も言うことはできません。

あなたの決定は、あなたが受け手に分け与える金額です。
回答は、数字のみで返してください。例えば「300」のように。
"""
        return prompt

    def make_decision(self, prompt: str) -> int:
        """
        Makes a decision by querying the LLM and parsing the response.

        Args:
            prompt: The prompt to send to the LLM.

        Returns:
            The integer decision made by the LLM.

        Raises:
            ValueError: If the LLM response cannot be parsed into an integer.
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7, # Add some variability
                max_tokens=10,
            )
            content = response.choices[0].message.content

            # Extract the first number found in the response
            match = re.search(r'\d+', content)
            if match:
                return int(match.group(0))
            else:
                raise ValueError(f"Could not parse an integer from the LLM response: '{content}'")

        except Exception as e:
            print(f"An error occurred while communicating with the OpenAI API: {e}")
            raise

if __name__ == '__main__':
    # This is a test block.
    # To run this, you must have the OPENAI_API_KEY environment variable set.
    # e.g., export OPENAI_API_KEY='your_key_here'

    print("Testing LLMAgent...")
    try:
        agent = LLMAgent(model="gpt-3.5-turbo") # Use a faster model for testing
        prompt = agent.create_dictator_prompt(total_endowment=1000)
        print("\n--- Generated Prompt ---")
        print(prompt)

        # Note: This will make a real API call and may incur costs.
        # We check if a dummy key is being used to prevent accidental runs.
        if os.environ.get("OPENAI_API_KEY") and "sk-..." not in os.environ.get("OPENAI_API_KEY"):
            decision = agent.make_decision(prompt)
            print("\n--- LLM Decision ---")
            print(f"The agent decided to offer: {decision}")
        else:
            print("\n--- LLM Decision (Skipped) ---")
            print("Skipping API call because OPENAI_API_KEY is not set or is a placeholder.")

    except ValueError as e:
        print(f"\nError: {e}")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
