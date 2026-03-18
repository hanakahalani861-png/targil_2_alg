def lcs_with_graphviz(x: str, y: str):
    nodes = []
    edges = []
    call_counter = 0

    def recursive_lcs(i, j, parent_id=None):
        nonlocal call_counter
        call_counter += 1
        current_id = call_counter
        
        # חיתוך המחרוזות הנוכחי לצורך התצוגה
        sub_x = x[i:] if i < len(x) else ""
        sub_y = y[j:] if j < len(y) else ""
        
        # חישוב התוצאה (LCS)
        if i == len(x) or j == len(y):
            result = 0
        elif x[i] == y[j]:
            result = 1 + recursive_lcs(i + 1, j + 1, current_id)
        else:
            a = recursive_lcs(i + 1, j, current_id)
            b = recursive_lcs(i, j + 1, current_id)
            result = max(a, b)
        
        # הוספת הקדקד לרשימה (מספר קריאה, מחרוזות, תוצאה)
        label = f"#{current_id}\\nX: '{sub_x}', Y: '{sub_y}'\\nResult: {result}"
        nodes.append(f'  {current_id} [label="{label}"];')
        
        # הוספת קשת אם יש הורה
        if parent_id is not None:
            edges.append(f'  {parent_id} -> {current_id};')
            
        return result

    # הרצת הרקורסיה
    final_result = recursive_lcs(0, 0)
    
    # יצירת פורמט DOT
    dot_output = "digraph LCS_Tree {\n"
    dot_output += "  node [shape=box, fontname=\"Arial\"];\n"
    dot_output += "\n".join(nodes) + "\n"
    dot_output += "\n".join(edges) + "\n"
    dot_output += "}"
    
    return dot_output, final_result

# הרצה לדוגמה
X = "ABC"
Y = "AC"
dot_code, result = lcs_with_graphviz(X, Y)

print("--- DOT CODE START ---")
print(dot_code)
print("--- DOT CODE END ---")
print(f"\nFinal LCS Result: {result}")