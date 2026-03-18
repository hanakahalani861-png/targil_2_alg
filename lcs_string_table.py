def lcs_with_memo_to_html(x: str, y: str, filename="lcs_table.html"):
    n, m = len(x), len(y)
    # יצירת טבלה ריקה (None) בגודל n+1 על m+1 (כולל מקרי הקצה)
    memo_table = [[None for _ in range(m + 1)] for _ in range(n + 1)]
    fill_order = 0

    def recursive_lcs(i, j):
        nonlocal fill_order
        
        # תנאי עצירה - הגענו לסוף אחת המחרוזות
        if i == n or j == m:
            return 0
        
        # בדיקה אם התוצאה כבר קיימת בטבלה
        if memo_table[i][j] is not None:
            return memo_table[i][j]['value']
        
        res_value = 0
        method = ""
        
        if x[i] == y[j]:
            # נמצאה התאמה
            res_value = 1 + recursive_lcs(i + 1, j + 1)
            method = f"Match: '{x[i]}'"
        else:
            # אין התאמה - לוקחים את המקסימום משני הכיוונים
            val_a = recursive_lcs(i + 1, j)
            val_b = recursive_lcs(i, j + 1)
            res_value = max(val_a, val_b)
            method = "Max(Down, Right)"
        
        # עדכון הטבלה במידע המבוקש
        fill_order += 1
        memo_table[i][j] = {
            'order': fill_order,
            'value': res_value,
            'method': method
        }
        
        return res_value

    # הרצת הפונקציה
    final_lcs = recursive_lcs(0, 0)

    # יצירת תוכן ה-HTML
    html_content = f"""
    <html>
    <head>
        <style>
            table {{ border-collapse: collapse; font-family: Arial, sans-serif; margin: 20px; }}
            th, td {{ border: 1px solid #ccc; padding: 10px; text-align: center; }}
            th {{ background-color: #f2f2f2; }}
            .header-cell {{ background-color: #e9ecef; font-weight: bold; }}
            .info {{ font-size: 0.8em; color: #555; }}
            .order {{ color: #007bff; font-weight: bold; }}
        </style>
    </head>
    <body>
        <h2>LCS Memoization Table</h2>
        <p>String X: <b>{x}</b>, String Y: <b>{y}</b> | Final LCS: <b>{final_lcs}</b></p>
        <table>
            <tr>
                <th>i \ j</th>
                {"".join([f"<th>{char} ({j})</th>" for j, char in enumerate(y)])}
                <th>End</th>
            </tr>
    """

    for i in range(n + 1):
        row_char = x[i] if i < n else "End"
        html_content += f"<tr><td class='header-cell'>{row_char} ({i})</td>"
        for j in range(m + 1):
            cell = memo_table[i][j]
            if cell:
                content = f"<span class='order'>#{cell['order']}</span><br>"
                content += f"<b>Val: {cell['value']}</b><br>"
                content += f"<span class='info'>{cell['method']}</span>"
            else:
                content = "0" if (i == n or j == m) else "-"
            html_content += f"<td>{content}</td>"
        html_content += "</tr>"

    html_content += """
        </table>
    </body>
    </html>
    """

    # שמירה לקובץ
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print(f"הטבלה נוצרה בהצלחה! פתחו את הקובץ: {filename}")
    return final_lcs

# הרצה
X_str = "ABCABC"
Y_str = "ABAB"
lcs_with_memo_to_html(X_str, Y_str)