import gurobipy as gp
from gurobipy import GRB

# Συντελεστές της αντικειμενικής συνάρτησης
coefficients = [
    6.484, 6.305, 6.758, 6.469, 6.401, 6.126, 6.374, 6.328,
    6.692, 6.291, 6.291, 6.594, 6.396, 6.350, 6.487, 6.687,
    6.347, 6.601, 6.332, 6.541, 6.634, 6.395, 6.556, 6.705,
    7.055, 6.370, 6.685, 7.050, 6.858, 6.565, 6.462, 6.394,
    6.501, 6.705, 7.050, 6.858, 6.565, 6.506, 6.696, 6.581,
    6.465, 6.679
]

# Περιορισμοί
constraints = [
    ([1, 2], 1),  # x1 + x2 = 1 (1 τερματοφύλακας)
    ([3, 4, 5, 6, 7, 8], 2),  # x3 + x4 + x5 + x6 + x7 + x8 = 2 (2 κεντρικοί αμυντικοί)
    ([9, 10], 1),  # x9 + x10 = 1 (1 δεξί μπακ)
    ([11, 12, 13], 1),  # x11 + x12 + x13 = 1 (1 αριστερό μπακ)
    ([14,15,16,17],1), #x14 + x15 + x16 + x17 = 1 (1 αμυντικός μέσος)
    ([18, 19, 20, 21], 1),  # x18 + x19 + x20 + x21 = 1 (1 κεντρικος μέσος)
    ([22,23,24,25,26,27],1), #x22 + x23 + x24 + x25 + x26 + x27 = 1 (1 επιθετικός μέσος)
    ([28, 29, 30, 31, 32, 33], 1),  # x28 + x29 + x30 + x31 + x32 + x33 = 1 (1 δεξί εξτρέμ)
    ([34, 35, 36, 37], 1),  # x34 + x35 + x36 + x37 = 1 (1 αριστερό εξτρέμ)
    ([38, 39, 40, 41, 42], 1),  # x38 + x39 + x40 + x41 + x42 = 1 (1 κεντρικός επιθετικός)
    ([5, 14], 1, GRB.LESS_EQUAL),  # x5 + x14 <= 1 (ο Ndoj να εμφανίζεται μια φορά)
    ([16, 18], 1, GRB.LESS_EQUAL),  # x16 + x18 <= 1 (ο Hezze να εμφανίζεται μια φορά)
    ([17, 19, 22], 1, GRB.LESS_EQUAL),  # x17 + x19 + x22 <= 1 (ο Alexandropoulos να εμφανίζεται μια φορά)
    ([20, 23], 1, GRB.LESS_EQUAL),  # x20 + x23 <= 1 (ο Chiquinho να εμφανίζεται μια φορά)
    ([21, 24, 34], 1, GRB.LESS_EQUAL),  # x21 + x24 + x34 <= 1 (ο Horta να εμφανίζεται μια φορά)
    ([25, 28, 35], 1, GRB.LESS_EQUAL),  # x25 + x28 + x35 <= 1 (ο Fortounis να εμφανίζεται μια φορά)
    ([29, 36], 1, GRB.LESS_EQUAL),  # x29 + x36 <= 1 (ο Podence να εμφανίζεται μια φορά)
    ([30, 37, 38], 1, GRB.LESS_EQUAL),  # x30 + x37 + x38 <= 1 (ο Masouras να εμφανίζεται μια φορά)
    ([33, 40], 1, GRB.LESS_EQUAL),  # x33 + x40 <= 1 (ο Navarro να εμφανίζεται μια φορά)
    ([27, 42], 1, GRB.LESS_EQUAL),  # x27 + x42 <= 1 (ο Jovetic να εμφανίζεται μια φορά)
    (list(range(1, 43)), 11)  # x1 + x2 + ... + x42 = 11 (Το σύνολο των παικτών να είναι 11)
]

# Λειτουργία για τη δημιουργία και την επίλυση του μοντέλου
def solve_bip(coefficients, fixed_vars=None):
    model = gp.Model("4-2-3-1")
    n = len(coefficients)

    # Δημιουργία μεταβλητών
    x = model.addVars(n, vtype=GRB.BINARY, name="x")

    # Ορισμός αντικειμενικής συνάρτησης
    model.setObjective(gp.quicksum(coefficients[i] * x[i] for i in range(n)), GRB.MAXIMIZE)

    # Προσθήκη περιορισμών
    for con in constraints:
        vars, rhs = con[:2]
        sense = con[2] if len(con) > 2 else GRB.EQUAL
        if sense == GRB.LESS_EQUAL:
            model.addConstr(gp.quicksum(x[i-1] for i in vars) <= rhs)
        else:
            model.addConstr(gp.quicksum(x[i-1] for i in vars) == rhs)

    # Εφαρμογή περιορισμών για fixed_vars
    if fixed_vars:
        for i, val in fixed_vars.items():
            model.addConstr(x[i-1] == val)

    # Βελτιστοποίηση
    model.optimize()

    # Αποτελέσματα
    if model.status == GRB.OPTIMAL:
        obj_val = model.ObjVal
        solution = model.getAttr('X', x)
        return obj_val, solution
    else:
        return None, None

# Αρχική λύση
initial_obj_val, initial_solution = solve_bip(coefficients)
print("Initial Objective Value:", initial_obj_val)

# Εύρεση των 11 παικτών που επιλέχθηκαν στην αρχική λύση
selected_players = [i+1 for i in range(len(initial_solution)) if initial_solution[i] == 1]

# Άνοιγμα αρχείου για εγγραφή αποτελεσμάτων
with open("absent_4_2_3_1.txt", "w") as file:
    file.write("4-2-3-1 Formation (Selected Players Only):\n")
    file.write(f"Initial Objective Value: {initial_obj_val}\n")
    file.write("Selected Players:\n")
    for player in selected_players:
        file.write(f"Player {player}\n")

    # Υπολογισμός συνέπειας της απουσίας κάθε παίκτη από την αρχική ενδεκάδα
    for absent_player_index in selected_players:
        # Προσθήκη περιορισμού που αποκλείει τον παίκτη
        fixed_vars = {absent_player_index: 0}

        # Λύση του προβλήματος χωρίς τον συγκεκριμένο παίκτη
        absent_obj_val, absent_solution = solve_bip(coefficients, fixed_vars=fixed_vars)
        file.write(f"\nObjective Value without Player {absent_player_index}: {absent_obj_val}\n")

        # Υπολογισμός της συνέπειας της απουσίας του παίκτη
        if absent_obj_val is not None:
            impact = initial_obj_val - absent_obj_val
            file.write(f"Impact of absence of Player {absent_player_index}: {impact}\n")
            
            # Εύρεση ποιος αντικαθιστά τον απόντα
            new_players = [i+1 for i in range(len(initial_solution)) if initial_solution[i] < absent_solution[i]]
            new_players = [p for p in new_players if p != absent_player_index and absent_solution[p-1] == 1]
            if impact != 0 and new_players:
                replacements = [p for p in new_players if initial_solution[p-1] == 0]
                if replacements:
                    file.write(f"Player {absent_player_index} is replaced by Player(s): {replacements}\n")
                else:
                    file.write(f"No valid replacement found for Player {absent_player_index}\n")
            else:
                file.write(f"No player replaced Player {absent_player_index}\n")
        else:
            file.write(f"Could not solve the problem without Player {absent_player_index}.\n")


