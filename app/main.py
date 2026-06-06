from app.data.loader import load_data
from app.data.profiler import profile_data
from app.agent.rca_agent import run_rca_agent


def main():
    path = "data/sample_wfm_data.csv"

    df = load_data(path)
    profile = profile_data(df)

    query = "Why is shift_code null for some employees?"

    result = run_rca_agent(profile, query)

    print("\n===== AI RCA RESULT =====\n")
    print(result)


if __name__ == "__main__":
    main()