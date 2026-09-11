"""
Blind Auction Program
=====================
Each bidder secretly enters their name and bid.
After all bids are placed, the highest bidder wins.
"""

import os


def clear_screen():
    """Clear the terminal screen to keep bids secret."""
    os.system("cls" if os.name == "nt" else "clear")


def get_bid(bidder_number: int) -> tuple[str, float]:
    """Prompt a single bidder for their name and bid amount."""
    print(f"\n{'='*40}")
    print(f"  Bidder #{bidder_number}")
    print(f"{'='*40}")

    while True:
        name = input("Enter your name: ").strip()
        if name:
            break
        print("  ❌  Name cannot be empty. Please try again.")

    while True:
        try:
            amount = float(input("Enter your bid amount: $"))
            if amount <= 0:
                print("  ❌  Bid must be a positive number.")
            else:
                return name, amount
        except ValueError:
            print("  ❌  Invalid amount. Please enter a number (e.g. 150 or 99.99).")


def find_winner(bids: dict[str, float]) -> tuple[str, float]:
    """Return the (name, amount) of the highest bidder."""
    winner = max(bids, key=bids.get)
    return winner, bids[winner]


def run_auction():
    """Main auction loop."""
    print("\n🔨  Welcome to the Blind Auction!")
    print("    All bids are kept secret until the end.\n")

    bids: dict[str, float] = {}
    bidder_number = 1

    while True:
        name, amount = get_bid(bidder_number)

        # If the name already exists, keep the higher of the two bids
        if name in bids:
            if amount > bids[name]:
                print(f"\n  ℹ️   {name} already has a bid. Updating to the higher amount.")
                bids[name] = amount
            else:
                print(f"\n  ℹ️   {name} already has a higher bid on record. Keeping original.")
        else:
            bids[name] = amount

        bidder_number += 1

        while True:
            more = input("\nAre there any other bidders? (yes / no): ").strip().lower()
            if more in ("yes", "y", "no", "n"):
                break
            print("  Please type 'yes' or 'no'.")

        if more in ("no", "n"):
            break

        clear_screen()
        print("\n🔨  Blind Auction — Next Bidder")

    # Reveal results
    clear_screen()
    print("\n" + "=" * 40)
    print("       🏆  AUCTION RESULTS  🏆")
    print("=" * 40)

    if not bids:
        print("No bids were placed.")
        return

    # Sort all bids for a nice display
    sorted_bids = sorted(bids.items(), key=lambda x: x[1], reverse=True)
    print(f"\n{'Rank':<6}{'Name':<25}{'Bid':>10}")
    print("-" * 41)
    for rank, (bidder, amount) in enumerate(sorted_bids, start=1):
        medal = "🥇" if rank == 1 else ("🥈" if rank == 2 else ("🥉" if rank == 3 else "  "))
        print(f"{medal} {rank:<4}{bidder:<25}${amount:>9,.2f}")

    winner, winning_bid = find_winner(bids)
    print("\n" + "=" * 40)
    print(f"  🎉  Winner: {winner}")
    print(f"  💰  Winning Bid: ${winning_bid:,.2f}")
    print("=" * 40 + "\n")


if __name__ == "__main__":
    run_auction()
