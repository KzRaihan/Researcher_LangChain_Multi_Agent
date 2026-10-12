
"""Entry point for the research assistant."""

from src.pipeline.pipeline import run_research_pipeline


def main() -> None:
    topic = "Latest developments in AI research"

    run_research_pipeline(topic)

    # print("\n" + "=" * 60)
    # print("FINAL PIPELINE SUMMARY")
    # print("=" * 60)

    # print(f"\nTopic: {result['topic']}")
    # print(f"Sources: {len(result['sources'])}")
    # print(f"Errors: {result['errors']}")

    # if result["report"]:
    #     print("\nResearch report:\n")
    #     print(result["report"])

    # if result["feedback"]:
    #     print("\nCritic feedback:\n")
    #     print(result["feedback"])


if __name__ == "__main__":
    main()
