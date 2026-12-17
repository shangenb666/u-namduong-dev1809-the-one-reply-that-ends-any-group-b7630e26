"""The One Reply That Ends Any Group-Chat Argument entry.

Mock-official ruling whose penalty Aunt Rosa has already escalated.
"""

ENTRY = "Ruling: the next 200-word text hosts Christmas dinner, buys Dad's ham, and explains cryptocurrency to Aunt Rosa; at 9:03 she already replied, 'Bring charts, cowards.'"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
