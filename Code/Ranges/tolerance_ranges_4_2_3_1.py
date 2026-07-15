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


def solve_model(coefficients):
    model = gp.Model("4-2-3-1")
    x = model.addVars(42, vtype=GRB.BINARY, name="x")
    model.setObjective(gp.quicksum(coefficients[i] * x[i] for i in range(42)), GRB.MAXIMIZE)
    
    for con in constraints:
        vars, rhs = con[:2]
        sense = con[2] if len(con) > 2 else GRB.EQUAL
        if sense == GRB.LESS_EQUAL:
            model.addConstr(gp.quicksum(x[i-1] for i in vars) <= rhs)
        else:
            model.addConstr(gp.quicksum(x[i-1] for i in vars) == rhs)
    
    model.optimize()
    if model.status == GRB.OPTIMAL:
        solution = {v.varName: v.x for v in model.getVars()}
        return model.objVal, solution
    else:
        return None, None

# Αρχική λύση
initial_obj_val, initial_solution = solve_model(coefficients)

def find_tolerance(index, coefficients, direction, delta=0.01):
    if index < 0 or index >= len(coefficients):
        raise ValueError("Index is out of bounds")
    
    original_value = coefficients[index]
    current_coefficients = coefficients.copy()  # Αντίγραφο της λίστας
    while True:
        new_value = original_value + delta * direction
        if new_value < 0 or new_value > 10:
            break  # Αποφυγή αρνητικών συντελεστών και τιμών πάνω από 10
        
        current_coefficients[index] = new_value
        new_obj_val, new_solution = solve_model(current_coefficients)
        
        if new_solution != initial_solution:
            return new_value
        
        delta += 0.05
    
    return original_value  # Επιστροφή στην αρχική τιμή αν δεν αλλάξει η λύση

# Ανοίγουμε το αρχείο για εγγραφή
with open("tolerance_ranges_4_2_3_1.txt", "w") as file:
    file.write("Tolerance ranges for formation 4-2-3-1\n")
    # Εκτελούμε για κάθε παίκτη (index από 0 έως 41)
    for index in range(42):
        try:
            lower_bound = find_tolerance(index, coefficients.copy(), -1)
            upper_bound = find_tolerance(index, coefficients.copy(), 1)
            result = f"Tolerance range for player {index+1}: ({lower_bound}, {upper_bound})"
            
            # Εκτύπωση αποτελέσματος
            print(result)
            
            # Εγγραφή στο αρχείο
            file.write(result + "\n")
        
        except ValueError as e:
            # Αν υπάρχει κάποιο λάθος, εκτυπώνουμε και γράφουμε στο αρχείο το σφάλμα
            error_message = f"Error for player {index+1}: {str(e)}"
            print(error_message)
            file.write(error_message + "\n")
