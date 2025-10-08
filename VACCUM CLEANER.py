def vacuum_cleaner(environment):
    position = 'A'  # Start at square A
    while 'Dirty' in environment.values():
        if environment[position] == 'Dirty':
            environment[position] = 'Clean'
            print(f"Cleaned {position}")
        position = 'B' if position == 'A' else 'A'

env = {'A':'Dirty', 'B':'Dirty'}
vacuum_cleaner(env)
