"""
Basic usage examples for the VerifyForge Python SDK
"""

from verifyforge import VerifyForge
from verifyforge.errors import (
    VerifyForgeError,
    AuthenticationError,
    InsufficientCreditsError,
)


def main():
    # Initialize the client
    client = VerifyForge(api_key="your_api_key_here")

    # Example 1: Single email validation
    print("=" * 50)
    print("Example 1: Single Email Validation")
    print("=" * 50)

    try:
        result = client.validate("user@example.com")

        print(f"\nEmail: {result.data.email}")
        print(f"Valid: {result.data.is_valid}")
        print(f"Disposable: {result.data.disposable}")
        print(f"Role Account: {result.data.role_account}")
        print(f"Free Provider: {result.data.free_provider}")
        print(f"Reachability: {result.data.reachability}")
        print(f"\nCredits Used: {result.credits_used}")
        print(f"Credits Remaining: {result.remaining_credits}")

        # MX Records
        if result.data.mx_records_list:
            print("\nMX Records:")
            for mx in result.data.mx_records_list:
                print(f"  - {mx.exchange} (priority: {mx.priority})")

        # SMTP Analysis
        smtp = result.data.smtp
        print(f"\nSMTP Connection: {smtp.connection_successful}")
        if smtp.connection_successful:
            print(f"SMTP Accepts Mail: {smtp.accepts_mail}")

        # Suggestion
        if result.data.suggestion:
            print(f"\nDid you mean: {result.data.suggestion}")

    except AuthenticationError:
        print("Error: Invalid API key")
    except InsufficientCreditsError:
        print("Error: Insufficient credits")
    except VerifyForgeError as e:
        print(f"Error: {e}")

    # Example 2: Bulk email validation
    print("\n" + "=" * 50)
    print("Example 2: Bulk Email Validation")
    print("=" * 50)

    emails = [
        "user1@example.com",
        "user2@example.com",
        "user3@example.com",
        "invalid-email",
        "user1@example.com",  # Duplicate
    ]

    try:
        result = client.validate_bulk(emails)

        print(f"\nTotal Validated: {result.summary.total}")
        print(f"Duplicates Removed: {result.summary.duplicates_removed}")
        print(f"Credits Used: {result.credits_used}")
        print(f"Credits Remaining: {result.remaining_credits}")

        print("\nResults:")
        for item in result.results:
            status = "✓" if item.is_valid else "✗"
            print(f"{status} {item.email:<30} {item.reachable:>10}")

    except VerifyForgeError as e:
        print(f"Error: {e}")

    # Example 3: Using context manager
    print("\n" + "=" * 50)
    print("Example 3: Using Context Manager")
    print("=" * 50)

    with VerifyForge(api_key="your_api_key_here") as client:
        result = client.validate("test@example.com")
        print(f"Valid: {result.data.is_valid}")

    print("\n✨ Examples completed!")


if __name__ == "__main__":
    main()
