from collections import defaultdict

energy_memory_store = defaultdict(float)

energy_limit_store = defaultdict(lambda: defaultdict(float))

energy_today_store = defaultdict(lambda: defaultdict(float))

emergency_shutdown_store = defaultdict(int)