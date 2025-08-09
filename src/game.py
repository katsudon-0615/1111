class DictatorGame:
    """
    Implements the logic for the Dictator Game.
    """
    def __init__(self, total_endowment: int = 1000):
        """
        Initializes the game with a total amount of money to be distributed.

        Args:
            total_endowment: The total amount of money the dictator can distribute.
        """
        if total_endowment <= 0:
            raise ValueError("Total endowment must be positive.")
        self.total_endowment = total_endowment

    def play_round(self, offer: int) -> tuple[int, int]:
        """
        Processes the dictator's offer and calculates the payoffs.

        Args:
            offer: The amount the dictator offers to the other player.

        Returns:
            A tuple containing the dictator's payoff and the receiver's payoff.
            (dictator_payoff, receiver_payoff)
        """
        if not 0 <= offer <= self.total_endowment:
            raise ValueError(f"Offer must be between 0 and {self.total_endowment}.")

        dictator_payoff = self.total_endowment - offer
        receiver_payoff = offer

        return (dictator_payoff, receiver_payoff)

if __name__ == '__main__':
    # A simple example of how to use the class
    game = DictatorGame(total_endowment=1000)

    # Simulate a dictator offering 300
    try:
        dictator_offer = 300
        payoffs = game.play_round(dictator_offer)
        print(f"Game: Dictator Game")
        print(f"Total Endowment: {game.total_endowment}")
        print(f"Dictator's Offer: {dictator_offer}")
        print(f"Payoffs -> Dictator: {payoffs[0]}, Receiver: {payoffs[1]}")
        print("-" * 20)
    except ValueError as e:
        print(f"Error: {e}")

    # Simulate an invalid offer
    try:
        invalid_offer = 1100
        print(f"Simulating invalid offer of {invalid_offer}...")
        game.play_round(invalid_offer)
    except ValueError as e:
        print(f"Successfully caught invalid offer: {e}")
