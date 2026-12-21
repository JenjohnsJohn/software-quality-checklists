def blockers(results, migration=False):
    required = ["tests", "review", "rollback"]
    if migration:
        required.append("restore")
    return [key for key in required if results.get(key) is not True]
