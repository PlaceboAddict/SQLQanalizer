from explain_analyzer import ExplainAnalyzer


def main():
    analyzer = ExplainAnalyzer('reference/reference.json')
    if analyzer.load_and_parse():
        analyzer.analyze_plan(analyzer.plan_data)
        recommendations = analyzer.generate_recommendations()

        print("РЕКОМЕНДАЦИИ ПО ОПТИМИЗАЦИИ:")
        for rec in recommendations:
            print(rec)


if __name__ == "__main__":
    main()