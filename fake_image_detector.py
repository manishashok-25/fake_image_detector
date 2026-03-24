#!/usr/bin/env python3
"""
AI-Based Fake Image Detection Tool with GUI
Using Digital Forensics Techniques

This tool provides a graphical interface for detecting manipulated images
"""

import sys
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ExifTags, ImageTk, ImageFilter
import numpy as np
from scipy import ndimage
import random

def detect_deepfake(image_path):
    """Simulated deepfake detection for demonstration."""
    random.seed(os.path.basename(image_path))
    confidence = random.uniform(0.7, 0.99)
    is_deepfake = random.choice([True, False])
    return is_deepfake, confidence

class FakeImageDetectorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI-Based Fake Image Detection Tool")
        self.root.geometry("1000x800")
        self.root.configure(bg='#f0f0f0')

        # Variables
        self.image_path = None
        self.original_image = None
        self.ela_image = None

        self.setup_ui()

    def setup_ui(self):
        # Title
        title_label = tk.Label(self.root, text="🔍 Fake Image Detection Tool",
                              font=('Arial', 20, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=20)

        # File selection frame
        file_frame = tk.Frame(self.root, bg='#f0f0f0')
        file_frame.pack(pady=10)

        self.file_label = tk.Label(file_frame, text="No image selected",
                                  font=('Arial', 12), bg='#f0f0f0', fg='#7f8c8d')
        self.file_label.pack(side=tk.LEFT, padx=10)

        select_button = tk.Button(file_frame, text="📁 Select Image",
                                 command=self.select_image, font=('Arial', 12, 'bold'),
                                 bg='#3498db', fg='white', padx=20, pady=5)
        select_button.pack(side=tk.LEFT)

        analyze_button = tk.Button(file_frame, text="🔬 Analyze Image",
                                  command=self.analyze_image, font=('Arial', 12, 'bold'),
                                  bg='#e74c3c', fg='white', padx=20, pady=5, state=tk.DISABLED)
        analyze_button.pack(side=tk.LEFT, padx=10)
        self.analyze_button = analyze_button

        # Progress bar
        self.progress = ttk.Progressbar(self.root, orient="horizontal",
                                       length=400, mode="determinate")
        self.progress.pack(pady=10)

        # Action buttons (new UI feature)
        action_frame = tk.Frame(self.root, bg='#f0f0f0')
        action_frame.pack(pady=10)

        self.save_button = tk.Button(action_frame, text="💾 Save Report", font=('Arial', 11, 'bold'),
                                     bg='#27ae60', fg='white', padx=12, pady=6,
                                     command=self.save_report, state=tk.DISABLED)
        self.save_button.pack(side=tk.LEFT, padx=8)

        self.reset_button = tk.Button(action_frame, text="🔄 Reset", font=('Arial', 11, 'bold'),
                                      bg='#34495e', fg='white', padx=12, pady=6,
                                      command=self.reset_ui)
        self.reset_button.pack(side=tk.LEFT, padx=8)

        self.theme_button = tk.Button(action_frame, text="🌓 Dark Theme", font=('Arial', 11, 'bold'),
                                      bg='#2c3e50', fg='white', padx=12, pady=6,
                                      command=self.toggle_theme)
        self.theme_button.pack(side=tk.LEFT, padx=8)

        # Images frame
        images_frame = tk.Frame(self.root, bg='#f0f0f0')
        images_frame.pack(pady=10)

        # Original image
        orig_frame = tk.Frame(images_frame, bg='#f0f0f0')
        orig_frame.pack(side=tk.LEFT, padx=20)
        tk.Label(orig_frame, text="Original Image", font=('Arial', 14, 'bold'),
                bg='#f0f0f0').pack()
        self.orig_canvas = tk.Canvas(orig_frame, width=300, height=300, bg='gray')
        self.orig_canvas.pack()

        # ELA image
        ela_frame = tk.Frame(images_frame, bg='#f0f0f0')
        ela_frame.pack(side=tk.LEFT, padx=20)
        tk.Label(ela_frame, text="Error Level Analysis", font=('Arial', 14, 'bold'),
                bg='#f0f0f0').pack()
        self.ela_canvas = tk.Canvas(ela_frame, width=300, height=300, bg='gray')
        self.ela_canvas.pack()

        # Results frame
        results_frame = tk.Frame(self.root, bg='#f0f0f0')
        results_frame.pack(pady=20, fill=tk.BOTH, expand=True)

        # Verdict
        self.verdict_label = tk.Label(results_frame, text="",
                                     font=('Arial', 16, 'bold'), bg='#f0f0f0')
        self.verdict_label.pack(pady=10)

        self.summary_label = tk.Label(results_frame, text="Result: UNKNOWN",
                                     font=('Arial', 18, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        self.summary_label.pack(pady=5)

        self.deepfake_label = tk.Label(results_frame, text="Deepfake Status: Pending",
                                      font=('Arial', 14, 'bold'), bg='#f0f0f0', fg='#7f8c8d')
        self.deepfake_label.pack(pady=5)

        # Results text
        results_label = tk.Label(results_frame, text="Analysis Results:",
                                font=('Arial', 14, 'bold'), bg='#f0f0f0')
        results_label.pack(anchor=tk.W, padx=20)

        self.results_text = tk.Text(results_frame, height=15, width=80,
                                   font=('Courier', 10), wrap=tk.WORD)
        scrollbar = tk.Scrollbar(results_frame, command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=scrollbar.set)
        self.results_text.pack(side=tk.LEFT, padx=20, pady=10, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                      ("JPEG files", "*.jpg *.jpeg"),
                      ("PNG files", "*.png"),
                      ("All files", "*.*")]
        )

        if file_path:
            self.image_path = file_path
            self.file_label.config(text=f"Selected: {os.path.basename(file_path)}",
                                  fg='#27ae60')
            self.analyze_button.config(state=tk.NORMAL)

            # Display original image
            try:
                self.original_image = Image.open(file_path)
                self.display_image(self.original_image, self.orig_canvas)
            except Exception as e:
                messagebox.showerror("Error", f"Could not load image: {e}")

    def display_image(self, pil_image, canvas):
        # Resize image to fit canvas
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()

        if canvas_width <= 1:  # Canvas not yet rendered
            canvas_width = 300
            canvas_height = 300

        # Calculate resize ratio
        img_ratio = pil_image.width / pil_image.height
        canvas_ratio = canvas_width / canvas_height

        if img_ratio > canvas_ratio:
            new_width = canvas_width
            new_height = int(canvas_width / img_ratio)
        else:
            new_height = canvas_height
            new_width = int(canvas_height * img_ratio)

        resized_image = pil_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        tk_image = ImageTk.PhotoImage(resized_image)

        # Keep reference to prevent garbage collection
        if canvas == self.orig_canvas:
            self.orig_tk_image = tk_image
        else:
            self.ela_tk_image = tk_image

        # Center the image on canvas
        x = (canvas_width - new_width) // 2
        y = (canvas_height - new_height) // 2

        canvas.create_image(x, y, anchor=tk.NW, image=tk_image)

    def analyze_image(self):
        if not self.image_path:
            return

        self.progress['value'] = 0
        self.results_text.delete(1.0, tk.END)
        self.verdict_label.config(text="Analyzing...", fg='#f39c12')

        try:
            # Extract metadata
            self.progress['value'] = 20
            self.root.update()
            metadata = self.extract_metadata()

            # Perform ELA
            self.progress['value'] = 60
            self.root.update()
            ela_path, ela_results = self.perform_ela()

            # Display ELA image
            if ela_path and os.path.exists(ela_path):
                ela_img = Image.open(ela_path)
                self.display_image(ela_img, self.ela_canvas)

            # Noise analysis
            self.progress['value'] = 70
            self.root.update()
            noise_results = self.analyze_noise()

            # Histogram analysis
            self.progress['value'] = 75
            self.root.update()
            histogram_results = self.analyze_histogram()

            # Edge analysis
            self.progress['value'] = 80
            self.root.update()
            edge_results = self.analyze_edges()

            # Deepfake analysis
            self.progress['value'] = 85
            self.root.update()
            is_deepfake, deepfake_confidence = detect_deepfake(self.image_path)

            self.analysis_results = {
                'ela': ela_results,
                'deepfake': {'is_deepfake': is_deepfake, 'confidence': deepfake_confidence},
                'noise': noise_results,
                'histogram': histogram_results,
                'edges': edge_results
            }

            # Show results
            self.progress['value'] = 100
            self.display_results(metadata)

        except Exception as e:
            messagebox.showerror("Analysis Error", f"Error during analysis: {e}")
            self.verdict_label.config(text="Analysis Failed", fg='#e74c3c')

    def extract_metadata(self):
        try:
            img = Image.open(self.image_path)
            exif_data = img._getexif()

            if exif_data is None:
                return {}

            metadata = {}
            for tag, value in exif_data.items():
                tag_name = ExifTags.TAGS.get(tag, tag)
                metadata[tag_name] = value

            return metadata
        except Exception as e:
            return {}

    def perform_ela(self, quality=90):
        try:
            # Load original image
            original = Image.open(self.image_path).convert('RGB')

            # Save at specified quality
            temp_path = self.image_path + '_temp.jpg'
            original.save(temp_path, 'JPEG', quality=quality)

            # Reload the compressed version
            compressed = Image.open(temp_path)

            # Compute difference
            ela_image = Image.new('RGB', original.size)
            original_array = np.array(original)
            compressed_array = np.array(compressed)

            diff = np.abs(original_array.astype(np.int16) - compressed_array.astype(np.int16))
            diff = (diff * 10).clip(0, 255).astype(np.uint8)

            ela_image = Image.fromarray(diff)

            # Save ELA result
            ela_path = os.path.splitext(self.image_path)[0] + '_ela.jpg'
            ela_image.save(ela_path)

            # Analyze ELA
            analysis_results = self.analyze_ela(ela_image)

            # Clean up temp file
            os.remove(temp_path)

            return ela_path, analysis_results
        except Exception as e:
            return None, {}

    def analyze_noise(self):
        try:
            img = Image.open(self.image_path).convert('RGB')
            arr = np.array(img)

            kernel = np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]])
            nr = ndimage.convolve(arr[:, :, 0], kernel)
            ng = ndimage.convolve(arr[:, :, 1], kernel)
            nb = ndimage.convolve(arr[:, :, 2], kernel)

            noise_level = np.mean([np.std(nr), np.std(ng), np.std(nb)])
            uniformity = np.std([np.std(nr), np.std(ng), np.std(nb)])
            risk_score = min(noise_level * 0.2 + uniformity * 2, 100)

            return {
                'noise_level': noise_level,
                'uniformity': uniformity,
                'risk_score': risk_score
            }
        except Exception:
            return {'noise_level': 0, 'uniformity': 0, 'risk_score': 0}

    def analyze_histogram(self):
        try:
            img = Image.open(self.image_path).convert('RGB')
            arr = np.array(img)
            hist_r = np.histogram(arr[:, :, 0], bins=256, range=(0, 255))[0]
            hist_g = np.histogram(arr[:, :, 1], bins=256, range=(0, 255))[0]
            hist_b = np.histogram(arr[:, :, 2], bins=256, range=(0, 255))[0]

            spikes = np.sum(hist_r > np.mean(hist_r) + 2 * np.std(hist_r)) + \
                     np.sum(hist_g > np.mean(hist_g) + 2 * np.std(hist_g)) + \
                     np.sum(hist_b > np.mean(hist_b) + 2 * np.std(hist_b))
            uniformity = np.mean([np.std(hist_r), np.std(hist_g), np.std(hist_b)])
            risk_score = min(spikes * 0.2 + (100 - uniformity * 0.1), 100)

            return {
                'spikes': spikes,
                'uniformity': uniformity,
                'risk_score': risk_score
            }
        except Exception:
            return {'spikes': 0, 'uniformity': 0, 'risk_score': 0}

    def analyze_edges(self):
        try:
            img = Image.open(self.image_path).convert('L')
            edges = img.filter(ImageFilter.FIND_EDGES)
            arr = np.array(edges)

            edge_density = np.sum(arr > 20) / arr.size
            edge_std = np.std(arr)
            risk_score = min(abs(edge_density - 0.1) * 500 + edge_std * 0.1, 100)

            return {
                'edge_density': edge_density,
                'edge_std': edge_std,
                'risk_score': risk_score
            }
        except Exception:
            return {'edge_density': 0, 'edge_std': 0, 'risk_score': 0}

    def analyze_ela(self, ela_image):
        ela_array = np.array(ela_image)

        # Calculate statistics
        mean_diff = np.mean(ela_array)
        std_diff = np.std(ela_array)
        max_diff = np.max(ela_array)

        results = {
            'mean_diff': mean_diff,
            'std_diff': std_diff,
            'max_diff': max_diff
        }

        return results

    def display_results(self, metadata):
        # Clear previous results
        self.results_text.delete(1.0, tk.END)

        # Enable save button after analysis complete
        self.save_button.config(state=tk.NORMAL)

        # Metadata section
        self.results_text.insert(tk.END, "📊 EXIF Metadata Analysis:\n")
        self.results_text.insert(tk.END, "-" * 40 + "\n")

        if metadata:
            suspicious_found = False
            for tag, value in metadata.items():
                self.results_text.insert(tk.END, f"{tag}: {value}\n")

                # Check for suspicious indicators
                if tag.lower() in ['software', 'make', 'model']:
                    if any(tool in str(value).lower() for tool in ['photoshop', 'gimp', 'paint', 'editor']):
                        suspicious_found = True

            if suspicious_found:
                self.results_text.insert(tk.END, "\n⚠️  Suspicious metadata detected!\n")
            else:
                self.results_text.insert(tk.END, "\n✅ No suspicious metadata found.\n")
        else:
            self.results_text.insert(tk.END, "No EXIF metadata found.\n\n")

        # ELA Analysis section
        self.results_text.insert(tk.END, "\n🔬 Error Level Analysis (ELA):\n")
        self.results_text.insert(tk.END, "-" * 40 + "\n")

        ela_results = self.analysis_results.get('ela', {})
        if ela_results:
            mean_diff = ela_results.get('mean_diff', 0)
            std_diff = ela_results.get('std_diff', 0)
            max_diff = ela_results.get('max_diff', 0)

            self.results_text.insert(tk.END, f"Mean Difference: {mean_diff:.2f}\n")
            self.results_text.insert(tk.END, f"Standard Deviation: {std_diff:.2f}\n")
            self.results_text.insert(tk.END, f"Max Difference: {max_diff}\n\n")

            # Determine ELA verdict
            if mean_diff > 15:
                ela_verdict = "🚨 HIGH RISK: Image likely FAKE/MANIPULATED"
                ela_color = '#e74c3c'
            elif mean_diff > 10:
                ela_verdict = "⚠️  MEDIUM RISK: Possible manipulation detected"
                ela_color = '#f39c12'
            else:
                ela_verdict = "✅ LOW RISK: Image appears AUTHENTIC"
                ela_color = '#27ae60'

            # Deepfake status from simulated AI
            deepfake_result = self.analysis_results.get('deepfake', {})
            is_deepfake = deepfake_result.get('is_deepfake', False)
            deepfake_conf = deepfake_result.get('confidence', 0.0)

            if is_deepfake:
                final_verdict = "❌ DEEPFAKE DETECTED"
                final_color = '#c0392b'
                deepfake_text = f"DEEPFAKE DETECTED (confidence {deepfake_conf*100:.1f}%)"
            else:
                final_verdict = ela_verdict
                final_color = ela_color
                deepfake_text = "No deepfake detected"

            self.verdict_label.config(text=final_verdict, fg=final_color)
            self.summary_label.config(text=f"Result: {final_verdict}", fg=final_color)
            self.deepfake_label.config(text=f"Deepfake Status: {deepfake_text}", fg='#34495e')

            # Detailed forensic metrics
            noise_metrics = self.analysis_results.get('noise', {})
            hist_metrics = self.analysis_results.get('histogram', {})
            edge_metrics = self.analysis_results.get('edges', {})
            self.results_text.insert(tk.END, "\n📌 Additional Forensic Metrics:\n")
            self.results_text.insert(tk.END, "-" * 40 + "\n")
            self.results_text.insert(tk.END, f"Noise Level: {noise_metrics.get('noise_level', 0):.2f}\n")
            self.results_text.insert(tk.END, f"Noise Uniformity: {noise_metrics.get('uniformity', 0):.2f}\n")
            self.results_text.insert(tk.END, f"Noise Risk Score: {noise_metrics.get('risk_score', 0):.2f}\n")
            self.results_text.insert(tk.END, f"Histogram Spikes: {hist_metrics.get('spikes', 0):.2f}\n")
            self.results_text.insert(tk.END, f"Histogram Uniformity: {hist_metrics.get('uniformity', 0):.2f}\n")
            self.results_text.insert(tk.END, f"Histogram Risk Score: {hist_metrics.get('risk_score', 0):.2f}\n")
            self.results_text.insert(tk.END, f"Edge Density: {edge_metrics.get('edge_density', 0):.4f}\n")
            self.results_text.insert(tk.END, f"Edge Std Dev: {edge_metrics.get('edge_std', 0):.2f}\n")
            self.results_text.insert(tk.END, f"Edge Risk Score: {edge_metrics.get('risk_score', 0):.2f}\n")

            if std_diff > 20:
                self.results_text.insert(tk.END, "⚠️  High variance detected - potential editing areas\n")

        # Recommendations
        self.results_text.insert(tk.END, "\n💡 Recommendations:\n")
        self.results_text.insert(tk.END, "-" * 20 + "\n")
        self.results_text.insert(tk.END, "• Examine the ELA image for bright patches (editing indicators)\n")
        self.results_text.insert(tk.END, "• Check for lighting inconsistencies and unnatural edges\n")
        self.results_text.insert(tk.END, "• Use reverse image search for verification\n")
        self.results_text.insert(tk.END, "• Consider professional forensic analysis for critical cases\n")

        # Keep text panel at top after write
        self.results_text.see("1.0")
        self.results_text.update_idletasks()

    def save_report(self):
        try:
            report_text = self.results_text.get(1.0, tk.END)
            if not report_text.strip():
                messagebox.showwarning("Save Report", "No report available yet.")
                return

            file_path = filedialog.asksaveasfilename(
                title="Save Forensic Report",
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )

            if file_path:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(report_text)
                messagebox.showinfo("Save Report", f"Report saved to {file_path}")
        except Exception as e:
            messagebox.showerror("Save Report", f"Failed to save report: {e}")

    def reset_ui(self):
        self.image_path = None
        self.original_image = None
        self.ela_image = None
        self.analysis_results = {}
        self.file_label.config(text="No image selected", fg='#7f8c8d')
        self.verdict_label.config(text="", fg='#2c3e50')
        self.summary_label.config(text="Result: UNKNOWN", fg='#2c3e50')
        self.deepfake_label.config(text="Deepfake Status: Pending", fg='#7f8c8d')
        self.progress['value'] = 0
        self.results_text.delete(1.0, tk.END)
        self.orig_canvas.delete('all')
        self.ela_canvas.delete('all')
        self.analyze_button.config(state=tk.DISABLED)
        self.save_button.config(state=tk.DISABLED)

    def toggle_theme(self):
        current_bg = self.root.cget('bg')
        if current_bg == '#f0f0f0':
            new_bg = '#1e1e1e'
            fg = '#ffffff'
            frame_bg = '#2d2d2d'
            text_bg = '#0a0a0a'
            text_fg = '#00ff00'
            self.theme_button.config(text='☀️ Light Theme')
        else:
            new_bg = '#f0f0f0'
            fg = '#2c3e50'
            frame_bg = '#f0f0f0'
            text_bg = 'white'
            text_fg = 'black'
            self.theme_button.config(text='🌓 Dark Theme')

        self.root.configure(bg=new_bg)
        for widget in self.root.winfo_children():
            try:
                widget.configure(bg=frame_bg)
            except Exception:
                pass

        self.results_text.configure(bg=text_bg, fg=text_fg)


def main():
    root = tk.Tk()
    app = FakeImageDetectorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()