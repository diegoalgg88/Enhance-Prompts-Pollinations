import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk, filedialog
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, Any, List
from datetime import datetime
import sys

from config.config_manager import ConfigManager
from core.api_client import SecureAPIClient

class PromptEnhancerGUI:
    """Modern GUI whose interface is dynamically generated from a prompts file."""

    SKILL_TRANSLATIONS = {
        "no_politeness": "Sin Cortesía",
        "affirmative_sentencing": "Sentencias Afirmativas",
        "audience_integration": "Integrar Audiencia",
        "role_assignment": "Asignar Rol",
        "penalty_warning": "Advertencia de Penalización",
        "imperative_task": "Tarea Imperativa",
        "guideline_indicators": "Indicadores de Guía",
        "task_decomposition": "Desglose de Tarea",
        "fewshot_prompting": "Ejemplos (Few-Shot)",
        "echo_directive": "Directiva de Eco",
        "delimiters": "Delimitadores",
        "formatted_prompt": "Prompt Formateado",
        "output_primers": "Iniciadores de Salida",
        "cot_with_fewshot": "Razonamiento + Ejemplos"
    }

    PHRASE_TRANSLATIONS = {
        "step_by_step": "Paso a Paso",
        "tipping": "Propina ($200)",
        "explain_beginner": "Explicar a Principiante",
        "unbiased_response": "Respuesta Imparcial",
        "detailed_writing": "Escritura Detallada",
        "human_like_response": "Respuesta Natural",
        "important_to_career": "Importante para mi Carrera"
    }

    def __init__(self, config: ConfigManager, logger, api_token: str, prompts_data: Dict, history_manager=None, preset_manager=None) -> None:
        """Initializes the GUI.

        Args:
            config: The application's configuration manager.
            logger: The application's logger.
            api_token: The user's API token.
            prompts_data: The data for the prompts.
            history_manager: The history manager instance.
            preset_manager: The preset manager instance.
        """
        self.config = config
        self.logger = logger
        self.api_token = api_token
        self.prompts_data = prompts_data
        self.history_manager = history_manager
        self.preset_manager = preset_manager
        self.api_client = SecureAPIClient(config, logger, self.prompts_data, history_manager)

        self.root = tk.Tk()
        self.root.title("Mejorador de Prompts con IA v2.5.0")
        width = config.getint('APP', 'window_width', 1000)
        height = config.getint('APP', 'window_height', 800)
        self.root.geometry(f"{width}x{height}")
        self.root.state('zoomed')
        self.root.minsize(800, 600)

        self.setup_styles()

        self.status_var = tk.StringVar(value="Listo")
        self.history_limit = config.getint('APP', 'max_history', 100)

        # Main history storage (no longer categorized)
        self.conversation_log = [] 
        self.enhanced_history = []
        self.last_enhanced_prompt = ""

        # Load Skills and Phrases keys
        self.skills_map = self.prompts_data.get("skills", {})
        self.phrases_map = self.prompts_data.get("phrases_to_insert", {})
        
        # Variables to track checkbox states
        self.skill_vars: Dict[str, tk.BooleanVar] = {}
        self.phrase_vars: Dict[str, tk.BooleanVar] = {}

        self.create_menu()
        self.create_widgets()
        self.setup_event_handlers()

        self.executor = ThreadPoolExecutor(
            max_workers=2, thread_name_prefix="PromptEnhancer")
        self.logger.info(
            "Aplicación iniciada. Habilidades y Frases cargadas.")

    def setup_styles(self) -> None:
        """Sets up the styles for the GUI."""
        style = ttk.Style(self.root)
        try:
            if sys.platform == "win32":
                style.theme_use('winnative')
            elif sys.platform == "darwin":
                style.theme_use('aqua')
            else:
                style.theme_use('clam')
        except tk.TclError:
            style.theme_use('clam')
        style.configure('TButton', padding=(10, 5), font=('Arial', 10))
        style.configure('Primary.TButton', font=('Arial', 10, 'bold'))
        style.configure('TRadiobutton', font=('Arial', 9))
        style.configure('TCheckbutton', font=('Arial', 9))

    def create_menu(self) -> None:
        """Creates the main menu of the application."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(
            label="Exportar Conversación", command=self.export_history)
        file_menu.add_separator()
        file_menu.add_command(
            label="Ver Historial de Prompts", command=self.show_prompt_history)
        file_menu.add_separator()
        file_menu.add_command(label="Salir", command=self.on_closing)
        menubar.add_cascade(label="Archivo", menu=file_menu)
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Acerca de", command=self.show_help)
        menubar.add_cascade(label="Ayuda", menu=help_menu)

    def create_widgets(self) -> None:
        """Creates the main widgets of the application."""
        # Main layout: Left sidebar for controls, Right area for chat
        main_paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Left Sidebar (Skills & Phrases)
        sidebar_frame = ttk.Frame(main_paned, width=300)
        main_paned.add(sidebar_frame, weight=1)

        # Right Content (Input & Chat)
        content_frame = ttk.Frame(main_paned)
        main_paned.add(content_frame, weight=3)

        self.create_sidebar_content(sidebar_frame)
        self.create_main_content(content_frame)
        self.create_status_bar()
        self.setup_text_tags()

    def create_sidebar_content(self, parent: ttk.Frame) -> None:
        """Creates the sidebar with skills and phrases selection."""
        # Scrollable Sidebar
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Presets Section
        if self.preset_manager:
            self.create_presets_ui(scrollable_frame)

        # Skills Section
        skills_frame = ttk.LabelFrame(scrollable_frame, text="Habilidades de Ingeniería", padding="10")
        skills_frame.pack(fill=tk.X, expand=True, padx=5, pady=5)
        
        # Add Select All / None for Skills
        skills_btn_frame = ttk.Frame(skills_frame)
        skills_btn_frame.pack(fill=tk.X, pady=(0, 5))
        ttk.Button(skills_btn_frame, text="Todos", width=6, command=lambda: self.toggle_all(self.skill_vars, True)).pack(side=tk.LEFT, padx=2)
        ttk.Button(skills_btn_frame, text="Ninguno", width=7, command=lambda: self.toggle_all(self.skill_vars, False)).pack(side=tk.LEFT, padx=2)

        for key, data in self.skills_map.items():
            var = tk.BooleanVar(value=False)
            self.skill_vars[key] = var
            # Use Spanish translation if available, otherwise fallback to key title
            display_text = self.SKILL_TRANSLATIONS.get(key, key.replace("_", " ").title())
            cb = ttk.Checkbutton(skills_frame, text=display_text, variable=var)
            cb.pack(anchor='w', pady=2)
            
        # Phrases Section
        phrases_frame = ttk.LabelFrame(scrollable_frame, text="Insertar Frases", padding="10")
        phrases_frame.pack(fill=tk.X, expand=True, padx=5, pady=5)

        phrases_btn_frame = ttk.Frame(phrases_frame)
        phrases_btn_frame.pack(fill=tk.X, pady=(0, 5))
        ttk.Button(phrases_btn_frame, text="Todos", width=6, command=lambda: self.toggle_all(self.phrase_vars, True)).pack(side=tk.LEFT, padx=2)
        ttk.Button(phrases_btn_frame, text="Ninguno", width=7, command=lambda: self.toggle_all(self.phrase_vars, False)).pack(side=tk.LEFT, padx=2)

        for key, text in self.phrases_map.items():
            var = tk.BooleanVar(value=False)
            self.phrase_vars[key] = var
            # Use Spanish translation if available, otherwise fallback to key title
            display_text = self.PHRASE_TRANSLATIONS.get(key, key.replace("_", " ").title())
            cb = ttk.Checkbutton(phrases_frame, text=display_text, variable=var)
            cb.pack(anchor='w', pady=2)

    def toggle_all(self, vars_dict: Dict[str, tk.BooleanVar], state: bool) -> None:
        """Toggles all checkboxes in a dictionary."""
        for var in vars_dict.values():
            var.set(state)

    def create_main_content(self, parent: ttk.Frame) -> None:
        """Creates the input and chat area."""
        # Chat History Area
        chat_frame = ttk.LabelFrame(parent, text="Historial de Conversación", padding="10")
        chat_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.chat_history = scrolledtext.ScrolledText(
            chat_frame, wrap=tk.WORD, state=tk.DISABLED, font=('Arial', 10), relief=tk.SOLID, borderwidth=1)
        self.chat_history.pack(fill=tk.BOTH, expand=True)
        self.create_chat_context_menu()

        # Input Area
        input_container = ttk.Frame(parent)
        input_container.pack(fill=tk.X, pady=(0, 5))
        
        prompt_frame = ttk.LabelFrame(input_container, text="Entrada de Prompt", padding="10")
        prompt_frame.pack(fill=tk.X, expand=True)
        
        self.prompt_text = tk.Text(prompt_frame, height=4, wrap=tk.WORD, font=(
            'Arial', 11), relief=tk.SOLID, borderwidth=1)
        self.prompt_text.pack(fill=tk.X, expand=True)
        self.prompt_text.focus()

        # Controls
        controls_frame = ttk.Frame(input_container, padding=(0, 5))
        controls_frame.pack(fill=tk.X)

        self.enhance_btn = ttk.Button(
            controls_frame, text="Mejorar Prompt", command=self.enhance_prompt, style='Primary.TButton')
        self.enhance_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        self.copy_btn = ttk.Button(
            controls_frame, text="Copiar Resultado", command=self.copy_last_prompt, state=tk.DISABLED)
        self.copy_btn.pack(side=tk.LEFT, padx=5, pady=5)

        clear_hist_btn = ttk.Button(
            controls_frame, text="Borrar Historial", command=self.clear_history)
        clear_hist_btn.pack(side=tk.RIGHT, padx=5, pady=5)

    def create_status_bar(self) -> None:
        """Creates the status bar at the bottom of the application."""
        status_frame = ttk.Frame(self.root)
        status_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)

        self.progress_bar = ttk.Progressbar(status_frame, mode='indeterminate')
        self.progress_bar.pack(side=tk.RIGHT, padx=(0, 5))

        status_label = ttk.Label(status_frame, textvariable=self.status_var)
        status_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.progress_bar.pack_forget()

    def setup_text_tags(self) -> None:
        """Sets up the text tags for the chat history."""
        self.chat_history.tag_config(
            'user', foreground='blue', font=('Arial', 10, 'bold'))
        self.chat_history.tag_config('enhanced', foreground='green')
        self.chat_history.tag_config(
            'error', foreground='red', font=('Arial', 10, 'bold'))
        self.chat_history.tag_config(
            'timestamp', foreground='gray', font=('Arial', 8))

    def create_chat_context_menu(self) -> None:
        """Creates the context menu for the chat history."""
        self.chat_menu = tk.Menu(self.root, tearoff=0)
        self.chat_menu.add_command(label="Copiar", command=self.copy_selection)
        self.chat_menu.add_separator()
        self.chat_menu.add_command(
            label="Exportar Historial", command=self.export_history)
        self.chat_menu.add_command(
            label="Borrar Historial", command=self.clear_history)

    def setup_event_handlers(self) -> None:
        """Sets up the event handlers for the application."""
        self.root.bind('<Control-Return>', lambda e: self.enhance_prompt())
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.chat_history.bind(
            '<Button-3>', lambda e: self.chat_menu.tk_popup(e.x_root, e.y_root))

    def update_chat_history(self, message: str, tag: str, add_timestamp: bool = True) -> None:
        """Updates the chat history with a new message."""
        timestamp = datetime.now().strftime('%H:%M:%S')
        log_entry = (timestamp, message, tag, add_timestamp)
        self.conversation_log.append(log_entry)

        def _update():
            self.chat_history.config(state=tk.NORMAL)
            if add_timestamp:
                self.chat_history.insert(
                    tk.END, f"[{timestamp}] ", "timestamp")
            
            # Add a small visual separator for enhanced prompts
            prefix = ""
            if tag == "enhanced":
                 prefix = ">>>> "

            self.chat_history.insert(tk.END, f"{prefix}{message}\n\n", tag)
            self.chat_history.config(state=tk.DISABLED)
            self.chat_history.see(tk.END)
        self.root.after(0, _update)

    def enhance_prompt(self) -> None:
        """Enhances the user's prompt."""
        user_prompt = self.prompt_text.get('1.0', tk.END).strip()
        if not user_prompt:
            messagebox.showwarning(
                "Entrada Requerida", "Por favor ingresa un prompt para mejorar.", parent=self.root)
            return

        # Gather selections
        selected_skills = [k for k, v in self.skill_vars.items() if v.get()]
        selected_phrases = [k for k, v in self.phrase_vars.items() if v.get()]

        self.enhance_btn.config(state=tk.DISABLED)
        self.copy_btn.config(state=tk.DISABLED)
        self.status_var.set(f"Mejorando prompt con {len(selected_skills)} habilidades...")
        self.progress_bar.pack(side=tk.RIGHT, padx=(0, 5))
        self.progress_bar.start(10)
        
        self.update_chat_history(f"Original: {user_prompt}", "user")
        if selected_skills:
            self.update_chat_history(f"Skills applied: {', '.join(selected_skills).replace('_', ' ')}", "timestamp", False)
        
        self.executor.submit(self._enhance_prompt_worker,
                             user_prompt, self.api_token, selected_skills, selected_phrases)

    def _enhance_prompt_worker(self, prompt: str, token: str, skills: List[str], phrases: List[str]) -> None:
        """Worker thread for enhancing the prompt."""
        result = self.api_client.enhance_prompt(prompt, token, skills, phrases)
        self.root.after(0, self._handle_enhancement_result, result)

    def _handle_enhancement_result(self, result: Dict[str, Any]) -> None:
        """Handles the result of the prompt enhancement."""
        self.progress_bar.stop()
        self.progress_bar.pack_forget()
        self.enhance_btn.config(state=tk.NORMAL)

        if result.get('success'):
            enhanced_prompt = result['enhanced_prompt']
            self.last_enhanced_prompt = enhanced_prompt
            self.enhanced_history.append(enhanced_prompt)
            if len(self.enhanced_history) > self.history_limit:
                self.enhanced_history.pop(0)
            
            self.update_chat_history(f"{enhanced_prompt}", "enhanced")
            
            self.status_var.set("Prompt mejorado exitosamente.")
            self.copy_btn.config(state=tk.NORMAL)
            self.prompt_text.delete('1.0', tk.END)
        else:
            error_message = result.get('error', 'Ocurrió un error desconocido.')
            self.update_chat_history(f"Error: {error_message}", "error")
            self.status_var.set(f"Error: {error_message}")
            messagebox.showerror("Falló la Mejora", error_message, parent=self.root)

    def clear_history(self) -> None:
        """Clears the session history."""
        if messagebox.askyesno("Confirmar Borrado", "¿Estás seguro de que quieres borrar el historial actual?", icon='warning', parent=self.root):
            self.conversation_log.clear()
            self.enhanced_history.clear()
            self.last_enhanced_prompt = ""
            self.chat_history.config(state=tk.NORMAL)
            self.chat_history.delete('1.0', tk.END)
            self.chat_history.config(state=tk.DISABLED)
            self.copy_btn.config(state=tk.DISABLED)
            self.status_var.set("Historial borrado.")

    def copy_last_prompt(self) -> None:
        """Copies the last enhanced prompt to the clipboard."""
        if self.last_enhanced_prompt:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.last_enhanced_prompt)
            self.status_var.set("Resultado copiado al portapapeles.")
        else:
            self.status_var.set("No hay resultado para copiar.")

    def copy_selection(self) -> None:
        """Copies the selected text from the chat history to the clipboard."""
        try:
            selected = self.chat_history.selection_get()
            self.root.clipboard_clear()
            self.root.clipboard_append(selected)
            self.status_var.set("Selección copiada al portapapeles.")
        except tk.TclError:
            pass

    def export_history(self) -> None:
        """Exports the current conversation history to a text file."""
        if not self.conversation_log:
            messagebox.showwarning(
                "Exportación Vacía", "No hay historial para exportar.", parent=self.root)
            return
        content = "\n\n".join(
            [f"[{ts}] {msg}" if add_ts else msg for ts, msg, _, add_ts in self.conversation_log])
        filename = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[
            ("Archivos de Texto", "*.txt"), ("Archivos Markdown", "*.md")], title="Exportar Conversación", parent=self.root)
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                self.status_var.set(f"Historial exportado a {filename}")
            except Exception as e:
                self.logger.error(f"Error exporting history: {e}")
                messagebox.showerror(
                    "Error de Exportación", f"No se pudo exportar el historial: {e}", parent=self.root)
    
    def show_prompt_history(self) -> None:
        """Shows the prompt history window."""
        try:
            if not self.history_manager:
                 messagebox.showerror("Error", "History manager not available.", parent=self.root)
                 return
            history_manager = self.history_manager
            history = history_manager.get_history()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load prompt history: {e}", parent=self.root)
            return

        history_win = tk.Toplevel(self.root)
        history_win.title("Historial de Prompts")
        history_win.geometry("900x600")
        history_win.minsize(600, 400)

        # Create frames
        top_frame = ttk.Frame(history_win)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        list_frame = ttk.Frame(history_win)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        button_frame = ttk.Frame(history_win)
        button_frame.pack(fill=tk.X, padx=10, pady=5)

        # Top frame with filter options
        ttk.Label(top_frame, text="Filtrar:").pack(side=tk.LEFT, padx=(0, 5))
        filter_var = tk.StringVar(value="todos")
        filter_combo = ttk.Combobox(top_frame, textvariable=filter_var, 
                                   values=["todos", "favoritos"], state="readonly", width=15)
        filter_combo.pack(side=tk.LEFT, padx=(0, 10))
        
        def refresh_list():
            try:
                if filter_var.get() == "favoritos":
                    filtered_history = history_manager.get_history(include_favorites_only=True)
                else:
                    filtered_history = history_manager.get_history()
                
                listbox.delete(0, tk.END)
                for entry in reversed(filtered_history):  # Show newest first
                    timestamp = entry.get("timestamp", "")[:19].replace("T", " ")
                    prompt_type = entry.get("prompt_type", "Unknown")
                    favorite = "★ " if entry.get("is_favorite", False) else "☆ "
                    display_text = f"[{timestamp}] {favorite}{prompt_type}: {entry.get('original_prompt', '')[:50]}..."
                    listbox.insert(tk.END, display_text)
            except Exception as e:
                messagebox.showerror("Error", f"Falló al actualizar historial: {e}", parent=history_win)

        ttk.Button(top_frame, text="Actualizar", command=refresh_list).pack(side=tk.LEFT)

        # Listbox with scrollbar
        listbox = tk.Listbox(list_frame, font=("Consolas", 10))
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=listbox.yview)
        listbox.configure(yscrollcommand=scrollbar.set)
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Button frame
        toggle_btn = ttk.Button(button_frame, text="Alternar Favorito", state=tk.DISABLED)
        view_btn = ttk.Button(button_frame, text="Ver Detalles", state=tk.DISABLED)
        copy_btn = ttk.Button(button_frame, text="Copiar Mejorado", state=tk.DISABLED)
        delete_btn = ttk.Button(button_frame, text="Borrar", state=tk.DISABLED)
        
        toggle_btn.pack(side=tk.LEFT, padx=5)
        view_btn.pack(side=tk.LEFT, padx=5)
        copy_btn.pack(side=tk.LEFT, padx=5)
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Borrar Todo el Historial", 
                  command=lambda: (history_manager.clear_history(), refresh_list())).pack(side=tk.RIGHT, padx=5)

        def on_select(event):
            """Handle listbox selection."""
            selection = listbox.curselection()
            if not selection:
                toggle_btn.config(state=tk.DISABLED)
                view_btn.config(state=tk.DISABLED)
                copy_btn.config(state=tk.DISABLED)
                delete_btn.config(state=tk.DISABLED)
                return
                
            index = selection[0]
            # Get the actual index in the history (reversed)
            actual_index = len(history_manager.get_history()) - 1 - index # Simplified for now
            
            try:
                if filter_var.get() == "favorites":
                    entries = history_manager.get_history(include_favorites_only=True)
                    actual_index = len(entries) - 1 - index

                else:
                    entries = history_manager.get_history()
                    actual_index = len(entries) - 1 - index
                    
                if 0 <= actual_index < len(entries):
                    selected_entry = entries[actual_index]
                    entry_id = selected_entry.get("id", 0)
                    
                    # Update button states
                    toggle_btn.config(state=tk.NORMAL, 
                                    command=lambda: (
                                        history_manager.toggle_favorite(entry_id),
                                        refresh_list()
                                    ))
                    view_btn.config(state=tk.NORMAL,
                                  command=lambda: self.show_prompt_details(selected_entry))
                    copy_btn.config(state=tk.NORMAL,
                                  command=lambda: (
                                        self.root.clipboard_clear(),
                                        self.root.clipboard_append(selected_entry.get("enhanced_prompt", "")),
                                        self.status_var.set("Prompt mejorado copiado al portapapeles.")
                                  ))
                    delete_btn.config(state=tk.NORMAL,
                                    command=lambda: (
                                        history_manager.delete_entry(entry_id),
                                        refresh_list()
                                    ))
            except Exception as e:
                pass # Selection error or index out of bounds

        def on_filter_change(event):
            refresh_list()
            
        filter_combo.bind("<<ComboboxSelected>>", on_filter_change)
        
        # Initial population
        refresh_list()
        
        listbox.bind("<<ListboxSelect>>", on_select)
        self.root.wait_window(history_win)

    def show_prompt_details(self, entry: dict) -> None:
        """Shows details of a prompt entry."""
        details_win = tk.Toplevel(self.root)
        details_win.title("Detalles del Prompt")
        details_win.geometry("700x500")
        details_win.minsize(500, 400)

        # Create notebook for tabs
        notebook = ttk.Notebook(details_win)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Original prompt tab
        original_frame = ttk.Frame(notebook)
        notebook.add(original_frame, text="Prompt Original")
        original_text = scrolledtext.ScrolledText(original_frame, wrap=tk.WORD, font=("Consolas", 11))
        original_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        original_text.insert(tk.END, entry.get("original_prompt", ""))
        original_text.config(state=tk.DISABLED)

        # Enhanced prompt tab
        enhanced_frame = ttk.Frame(notebook)
        notebook.add(enhanced_frame, text="Prompt Mejorado")
        enhanced_text = scrolledtext.ScrolledText(enhanced_frame, wrap=tk.WORD, font=("Consolas", 11))
        enhanced_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        enhanced_text.insert(tk.END, entry.get("enhanced_prompt", ""))
        enhanced_text.config(state=tk.DISABLED)
        
        # Button frame
        button_frame = ttk.Frame(details_win)
        button_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Button(button_frame, text="Copiar Original", 
                  command=lambda: (
                      self.root.clipboard_clear(),
                      self.root.clipboard_append(entry.get("original_prompt", "")),
                      self.status_var.set("Prompt original copiado al portapapeles.")
                  )).pack(side=tk.LEFT, padx=5)

        ttk.Button(button_frame, text="Copiar Mejorado",
                  command=lambda: (
                      self.root.clipboard_clear(),
                      self.root.clipboard_append(entry.get("enhanced_prompt", "")),
                      self.status_var.set("Prompt mejorado copiado al portapapeles.")
                  )).pack(side=tk.LEFT, padx=5)

        ttk.Button(button_frame, text="Cerrar", command=details_win.destroy).pack(side=tk.RIGHT, padx=5)

    def show_help(self) -> None:
        """Shows the about dialog."""
        messagebox.showinfo(
            "Acerca de", "Pollinations.ai Prompt Enhancer v2.5.0\n\nCreado por Diego Gonzalez\nContacto: diegoalgg88@gmail.com\n\nHerramienta para mejorar prompts usando IA, con habilidades personalizables.", parent=self.root)

    def on_closing(self) -> None:
        """Handles the closing of the application."""
        if messagebox.askokcancel("Salir", "¿Quieres salir de la aplicación?", parent=self.root, icon='question'):
            self.executor.shutdown(wait=False, cancel_futures=True)
            self.root.destroy()
    def create_presets_ui(self, parent) -> None:
        """Creates the Presets UI section."""
        presets_frame = ttk.LabelFrame(parent, text="Presets (Configuraciones)", padding="10")
        presets_frame.pack(fill=tk.X, expand=True, padx=5, pady=5)
        
        # Dropdown
        self.preset_var = tk.StringVar()
        self.preset_combo = ttk.Combobox(presets_frame, textvariable=self.preset_var, state="readonly")
        self.preset_combo.pack(fill=tk.X, pady=(0, 5))
        self.update_preset_list()
        
        # Buttons
        btn_frame = ttk.Frame(presets_frame)
        btn_frame.pack(fill=tk.X)
        
        ttk.Button(btn_frame, text="Cargar", command=self.load_preset).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)
        ttk.Button(btn_frame, text="Guardar", command=self.save_preset_dialog).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)
        ttk.Button(btn_frame, text="Borrar", command=self.delete_preset).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)

        # Load Default if exists
        self.root.after(100, self.load_default_preset)

    def update_preset_list(self) -> None:
        """Updates the presets dropdown list."""
        if self.preset_manager:
            names = self.preset_manager.get_all_names()
            self.preset_combo['values'] = names
            if names:
                if "Default" in names:
                    self.preset_combo.set("Default")
                else:
                    self.preset_combo.current(0)
    
    def load_preset(self) -> None:
        """Loads the selected preset."""
        name = self.preset_var.get()
        if not name: return
        
        preset = self.preset_manager.get_preset(name)
        if preset:
            # Clear all first
            self.toggle_all(self.skill_vars, False)
            self.toggle_all(self.phrase_vars, False)
            
            # Apply skills
            for skill in preset.get("skills", []):
                if skill in self.skill_vars:
                    self.skill_vars[skill].set(True)
            
            # Apply phrases
            for phrase in preset.get("phrases", []):
                if phrase in self.phrase_vars:
                    self.phrase_vars[phrase].set(True)
            
            self.status_var.set(f"Preset '{name}' cargado.")

    def load_default_preset(self) -> None:
         """Loads the default preset automatically."""
         if self.preset_manager and "Default" in self.preset_manager.get_all_names():
             self.preset_var.set("Default")
             self.load_preset()
             self.logger.info("Default preset loaded.")

    def save_preset_dialog(self) -> None:
        """Opens a dialog to save a preset."""
        from tkinter import simpledialog
        name = simpledialog.askstring("Guardar Preset", "Nombre de la configuración:", parent=self.root)
        if name:
            if name == "": 
                 messagebox.showerror("Error", "Nombre inválido.", parent=self.root)
                 return
            
            # Gather current selection
            current_skills = [k for k, v in self.skill_vars.items() if v.get()]
            current_phrases = [k for k, v in self.phrase_vars.items() if v.get()]
            
            if self.preset_manager.save_preset(name, current_skills, current_phrases):
                self.update_preset_list()
                self.preset_combo.set(name)
                self.status_var.set(f"Preset '{name}' guardado.")
                if name == "Default":
                     messagebox.showinfo("Default Guardado", "Esta configuración se cargará automáticamente al inicio.", parent=self.root)
            else:
                messagebox.showerror("Error", "No se pudo guardar el preset.", parent=self.root)

    def delete_preset(self) -> None:
        """Deletes the selected preset."""
        name = self.preset_var.get()
        if not name: return
        
        if messagebox.askyesno("Confirmar", f"¿Eliminar preset '{name}'?", parent=self.root):
            if self.preset_manager.delete_preset(name):
                self.update_preset_list()
                self.preset_var.set("")
                self.status_var.set(f"Preset '{name}' eliminado.")
            else:
                 messagebox.showerror("Error", "No se pudo eliminar el preset.", parent=self.root)

    def show_help(self) -> None:
        """Shows the about dialog."""
        messagebox.showinfo(
            "Acerca de", "Pollinations.ai Prompt Enhancer v2.5.0\n\nCreado por Diego Gonzalez\nContacto: diegoalgg88@gmail.com\n\nHerramienta para mejorar prompts usando IA, con habilidades personalizables.", parent=self.root)

    def on_closing(self) -> None:
        """Handles the closing of the application."""
        if messagebox.askokcancel("Salir", "¿Quieres salir de la aplicación?", parent=self.root, icon='question'):
            self.executor.shutdown(wait=False, cancel_futures=True)
            self.root.destroy()

    def run(self) -> None:
        """Runs the main loop of the application."""
        try:
            self.root.mainloop()
        except (KeyboardInterrupt, SystemExit):
            self.logger.info("Application closing.")
        finally:
            if hasattr(self, 'executor') and not self.executor._shutdown:
                self.executor.shutdown(wait=False, cancel_futures=True)
