import os
from src.game import DictatorGame
from src.agent import LLMAgent

def main():
    """
    Main function to run the Dictator Game simulation.
    """
    print("--- 行動経済学ゲームシミュレーションを開始します ---")

    # 1. Check for API Key
    # To run this simulation, you must set the OPENAI_API_KEY environment variable.
    # For example: export OPENAI_API_KEY='your_openai_api_key'
    if not os.environ.get("OPENAI_API_KEY"):
        print("\nエラー: 環境変数 `OPENAI_API_KEY` が設定されていません。")
        print("シミュレーションを実行するには、OpenAIのAPIキーを設定してください。")
        print("例: export OPENAI_API_KEY='your_key_here'")
        return

    # 2. Initialize Game and Agent
    total_endowment = 1000
    game = DictatorGame(total_endowment=total_endowment)

    # You can change the model here if you want to test different ones
    # e.g., "gpt-4o", "gpt-3.5-turbo"
    dictator_agent = LLMAgent(model="gpt-4o")

    print(f"\nゲーム: 独裁者ゲーム")
    print(f"総資産: {total_endowment}円")
    print(f"独裁者エージェント: {dictator_agent.model}")
    print("-" * 30)

    # 3. Run a single round of the game
    try:
        print("独裁者エージェントに決定を問い合わせています...")

        # The agent creates the prompt and gets the decision from the LLM
        prompt = dictator_agent.create_dictator_prompt(total_endowment)
        offer = dictator_agent.make_decision(prompt)

        print(f"エージェントの決定: {offer}円を分け与える。")

        # The game logic calculates the payoffs based on the agent's decision
        dictator_payoff, receiver_payoff = game.play_round(offer)

        # 4. Display results
        print("\n--- シミュレーション結果 ---")
        print(f"独裁者の提案額: {offer}円")
        print(f"独裁者の取り分: {dictator_payoff}円")
        print(f"受け手の取り分: {receiver_payoff}円")
        print("--------------------------")

    except ValueError as e:
        print(f"\nエラーが発生しました: {e}")
    except Exception as e:
        print(f"\n予期せぬエラーが発生しました: {e}")

if __name__ == "__main__":
    main()
