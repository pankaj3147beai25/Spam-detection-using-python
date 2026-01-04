import tkinter as tk
def spam(message, spam_words):
    spam_count = 0
    message_words = message.lower().split()
    for word in message_words:
        if word.strip("!,.?") in spam_words:
            spam_count += 1
    if spam_count >= 1:
        result_label.config(text="🚨 SPAM MESSAGE", fg="red")
    else:
        result_label.config(text="✅ NOT SPAM", fg="green")
spam_words = ["congratulations", "free", "winner", "prize", "cash", "selected", "gift"]

def check_spam():
    msg = message_entry.get()
    spam(msg, spam_words)

def refresh():
    message_entry.delete(0, tk.END)
    result_label.config(text="")


app = tk.Tk()

app.title("My Spam Checkout App")
app.geometry("500x350")
app.configure(bg="skyblue")
app.resizable(True, True)

label=tk.Label(app, text="Enter Message:", font=("Arial",14), fg="black", bg="skyblue")
label.pack(pady=15)
message_entry = tk.Entry(app, width=50, font=("Arial",12))
message_entry.pack(pady=15)

check_btn = tk.Button(app, text="Check Spam", bg="lightgreen", fg="black", font=("Arial",12), command=check_spam)
check_btn.pack(pady=10)

refresh_btn = tk.Button(app, text="Refresh", bg="lightyellow", fg="black", font=("Arial",12), command=refresh)
refresh_btn.pack(pady=10)

result_label = tk.Label(app, text="", font=("Arial",14), fg="red", bg="skyblue")
result_label.pack(pady=10)

app.mainloop()
