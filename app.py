import tkinter as tk
from reply import generate_reply  # adjust filename if needed


def generate_ai_reply():
    email_text = email_box.get("1.0", tk.END).strip()

    if not email_text:
        return

    ai_reply = generate_reply(email_text)

    reply_box.delete("1.0", tk.END)
    reply_box.insert(tk.END, ai_reply)


def send_reply():
    final_reply = reply_box.get("1.0", tk.END).strip()
    print("Sending reply:\n", final_reply)
    root.destroy()


def cancel():
    root.destroy()


# ---- GUI ----
root = tk.Tk()
root.title("AI Email Assistant")
root.geometry("600x500")

tk.Label(root, text="Email").pack()
email_box = tk.Text(root, height=10)
email_box.pack(fill="both", padx=10, pady=5)

tk.Button(root, text="Generate Reply", command=generate_ai_reply).pack(pady=5)

tk.Label(root, text="Reply (Editable)").pack()
reply_box = tk.Text(root, height=10)
reply_box.pack(fill="both", padx=10, pady=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Send", command=send_reply).pack(side="left", padx=5)
tk.Button(button_frame, text="Cancel", command=cancel).pack(side="left", padx=5)

root.mainloop()
