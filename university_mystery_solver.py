"""
CCS2600 Portfolio Exercise #3 - University Mystery CSP Solver
Uses backtracking search with constraint propagation (no external libraries needed).
"""

from itertools import permutations

# Attributes
SUBJECTS    = ['ComputerScience', 'Mathematics', 'Philosophy', 'History', 'Biology']
CARS        = ['Tesla', 'BMW', 'Mercedes', 'Volvo', 'Audi']
RESEARCH    = ['ArtificialIntelligence', 'ClimateChange', 'QuantumPhysics', 'Neuroscience', 'MedievalLiterature']
UNIVERSITIES = ['Cambridge', 'Oxford', 'MIT', 'Stanford', 'Harvard']
COLORS      = ['Blue', 'Red', 'Green', 'White', 'Yellow']
DRINKS      = ['Espresso', 'HerbalTea', 'GreenTea', 'BlackCoffee', 'Water']

def adjacent(a, b):
    return abs(a - b) == 1

def right_of(a, b):
    return a == b + 1

def solve():
    # Each permutation maps position index -> attribute
    for colors in permutations(range(5)):
        # Constraint 7: Mathematics -> red
        # Constraint 1: ComputerScience -> blue
        # Map: colors[i] is the color index for office i+1
        # We'll work with attribute arrays: attr[office_0..4]
        pass

    # Simpler flat approach: assign each attribute to offices 1-5
    # attr arrays indexed 0-4 (office 1-5)
    
    for subject in permutations(SUBJECTS):
        # C7: Mathematics office has red decor -> check after colors assigned
        # C11: Volvo professor teaches Philosophy
        for car in permutations(CARS):
            # C11: Volvo -> Philosophy
            if car[CARS.index('Volvo')] != subject.index('Philosophy') + 1:
                vol_pos = CARS.index('Volvo')
                phi_pos = SUBJECTS.index('Philosophy')
                if car[vol_pos] != phi_pos:
                    pass  # will handle below properly

            for research in permutations(RESEARCH):
                for university in permutations(UNIVERSITIES):
                    for color in permutations(COLORS):
                        for drink in permutations(DRINKS):
                            if check_all(subject, car, research, university, color, drink):
                                return subject, car, research, university, color, drink
    return None

# Better approach: use index-based permutations
# office i (0-indexed) has: subject[i], car[i], research[i], university[i], color[i], drink[i]

def solve2():
    subjects    = list(range(5))  # 0=CS,1=Math,2=Phil,3=Hist,4=Bio
    cars        = list(range(5))  # 0=Tesla,1=BMW,2=Mercedes,3=Volvo,4=Audi
    researches  = list(range(5))  # 0=AI,1=Climate,2=Quantum,3=Neuro,4=Medieval
    universities= list(range(5))  # 0=Cambridge,1=Oxford,2=MIT,3=Stanford,4=Harvard
    colors      = list(range(5))  # 0=Blue,1=Red,2=Green,3=White,4=Yellow
    drinks      = list(range(5))  # 0=Espresso,1=HerbalTea,2=GreenTea,3=BlackCoffee,4=Water

    for s in permutations(subjects):
        for c in permutations(colors):
            # C1: CS(0) office -> Blue(0)
            if c[s.index(0)] != 0: continue
            # C7: Math(1) office -> Red(1)
            if c[s.index(1)] != 1: continue
            for u in permutations(universities):
                # C4: office #1 (index 0) -> Cambridge(0)
                if u[0] != 0: continue
                # C10: Cambridge(0) office is next to Yellow(4) office
                cam_off = u.index(0)
                yel_off = c.index(4)
                if not adjacent(cam_off, yel_off): continue
                # C14: White(3) office -> MIT(2)
                if u[c.index(3)] != 2: continue
                # C15: Stanford(3) office is right of Harvard(4)
                if not right_of(u.index(3), u.index(4)): continue
                for ca in permutations(cars):
                    # C2: Oxford(1) -> Tesla(0)
                    if ca[u.index(1)] != 0: continue
                    # C11: Volvo(3) -> Philosophy(2)
                    if s[ca.index(3)] != 2: continue
                    # C5: BMW(1) office adjacent to Green(2) office
                    if not adjacent(ca.index(1), c.index(2)): continue
                    for r in permutations(researches):
                        # C8: Mercedes(2) -> QuantumPhysics(2)
                        if r[ca.index(2)] != 2: continue
                        # C12: Neuroscience(3) office adjacent to Audi(4) office
                        if not adjacent(r.index(3), ca.index(4)): continue
                        for d in permutations(drinks):
                            # C3: AI(0) -> Espresso(0)
                            if d[r.index(0)] != 0: continue
                            # C6: ClimateChange(1) -> HerbalTea(1)
                            if d[r.index(1)] != 1: continue
                            # C9: office #3 (index 2) -> GreenTea(2)
                            if d[2] != 2: continue
                            # C13: History(3) -> BlackCoffee(3)
                            if d[s.index(3)] != 3: continue
                            # All constraints passed!
                            return s, ca, r, u, c, d
    return None

result = solve2()
if result:
    s, ca, r, u, c, d = result
    print("=" * 60)
    print("SOLUTION FOUND")
    print("=" * 60)
    headers = ["Office", "Subject", "Car", "Research", "University", "Color", "Drink"]
    print(f"{'Office':<8} {'Subject':<16} {'Car':<10} {'Research':<22} {'University':<12} {'Color':<8} {'Drink'}")
    print("-" * 95)
    for i in range(5):
        print(f"  {i+1:<6} {SUBJECTS[s[i]]:<16} {CARS[ca[i]]:<10} {RESEARCH[r[i]]:<22} {UNIVERSITIES[u[i]]:<12} {COLORS[c[i]]:<8} {DRINKS[d[i]]}")
    print()
    med_office = r.index(4)
    print(f">>> The professor in office #{med_office+1} researches MEDIEVAL LITERATURE.")
    print(f"    Subject: {SUBJECTS[s[med_office]]}, Car: {CARS[ca[med_office]]}, University: {UNIVERSITIES[u[med_office]]}, Color: {COLORS[c[med_office]]}, Drink: {DRINKS[d[med_office]]}")
else:
    print("No solution found.")
