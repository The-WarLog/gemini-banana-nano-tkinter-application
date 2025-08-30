import tkinter as tk
from tkinter import ttk
from PIL import ImageTk, Image
from tkinter import messagebox
from tkinter import filedialog
import os
from gemini_banana.gemini_imgae import generate_gemini_image,generate_gemini_uploaded_image

global filepath

def generated_image():
    """
    Gets prompt from the textbox, generates an image, and displays it.
    """
    prompt = textbox.get("1.0", "end-1c")
    if not prompt.strip():
        messagebox.showwarning("Input Required", "Please enter a prompt in the textbox.")
        return

    try:
        # This function call is from your original code
        generate_gemini_image(prompt)

        
        # For better portability, consider making this a relative path or a configurable variable.
        image_path = r"C:\Users\divye\OneDrive\Pictures\Saved Pictures\gemini.png"
        
        img = Image.open(image_path)
        img = img.resize((500, 350), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(img)

       
        image_label.config(image=photo, text="") # Remove placeholder text
        image_label.image = photo # Keep a reference to avoid garbage collection

    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

"""this function is responsible for altering the uploaded image"""
def uploaded_image():
    global filepath 
    try:
        filepath = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
        #filepath = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
        if not filepath:
            print("No file selected.")
            return
        img1_path=filepath
        img1=Image.open(img1_path)
        img1=img1.resize((500,350),Image.Resampling.LANCZOS)
        phtot1=ImageTk.PhotoImage(img1)
        image_label.config(image=phtot1,text="")
        image_label.image=phtot1#foravoiding the garbage collection
        
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")
        return
def start_altering_the_image():
    global filepath
    image_to_alter=Image.open(filepath)
    try:
        prompt = textbox.get("1.0", "end-1c")
        if not filepath:
            messagebox.showwarning("Input Required", "Please upload an image.")
            return
        
        generate_gemini_uploaded_image(prompt,image_to_alter)
        img2_path=r"C:\Users\divye\OneDrive\Pictures\Saved Pictures\gemini.png"
        img2=Image.open(img2_path)
        img2=img2.resize((500,350),Image.Resampling.LANCZOS)
        phtot2=ImageTk.PhotoImage(img2)
        image_label_result.config(image=phtot2,text="")
        image_label_result.image=phtot2
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")
        return

#root
root = tk.Tk()
root.title("Gemini Image Generator")
# --- UI IMPROVEMENT: Increased default window size for two panels ---
root.geometry("1100x700")  
root.configure(bg="#e0e0e0") 

# Style Configuration 
style = ttk.Style(root)
style.theme_use('clam')

# Main Content Frame 
content_frame = ttk.Frame(root, padding="20")
content_frame.pack(expand=True, fill="both", padx=10, pady=10)

# --- UI IMPROVEMENT: Configure both columns to share space equally ---
content_frame.columnconfigure(0, weight=1) 
content_frame.columnconfigure(1, weight=1) 

# --- UI IMPROVEMENT: Configure the image row once with weight for vertical expansion ---
content_frame.rowconfigure(0, minsize=400, weight=1)

# Left image panel
image_label = ttk.Label(
    content_frame,
    text="Source Image Appears Here",
    background="#ffffff",
    borderwidth=2,
    relief="solid",
    anchor="center",
    font=("Helvetica", 12)
)
# --- UI IMPROVEMENT: Added padx for spacing between panels ---
image_label.grid(row=0, column=0, sticky="nsew", pady=(0, 20), padx=(0, 10))


# Right image panel
image_label_result = ttk.Label(
    content_frame,
    text="Result Image Appears Here",
    background="#ffffff",
    borderwidth=2,
    relief="solid",
    anchor="center",
    font=("Helvetica", 12)
)
# --- UI IMPROVEMENT: Added padx for spacing between panels ---
image_label_result.grid(row=0, column=1, sticky="nsew", pady=(0, 20), padx=(10, 0))


# Textbox for prompt
text_frame = ttk.Frame(content_frame)
text_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 15))

textbox = tk.Text(
    text_frame,
    height=5, 
    wrap="word", 
    font=("Helvetica", 11)
)
textbox.pack(expand=True, fill="both")

# --- UI IMPROVEMENT: Grouped all buttons into a dedicated frame for a clean layout ---
button_frame = ttk.Frame(content_frame)
button_frame.grid(row=2, column=0, columnspan=2, sticky="ew")
button_frame.columnconfigure(0, weight=1)
button_frame.columnconfigure(1, weight=1)
button_frame.columnconfigure(2, weight=1)

generate_button = ttk.Button(
    button_frame,
    text="Generate Image", 
    command=generated_image
)
generate_button.grid(row=0, column=0, sticky="ew", padx=5, ipady=8)

generate_upload_button = ttk.Button(
    button_frame,
    text="Upload Image", 
    command=uploaded_image
)
generate_upload_button.grid(row=0, column=1, sticky="ew", padx=5, ipady=8)

start_altering_button = ttk.Button(
    button_frame,
    text="Start Altering", 
    command=start_altering_the_image
)
start_altering_button.grid(row=0, column=2, sticky="ew", padx=5, ipady=8)


root.mainloop()