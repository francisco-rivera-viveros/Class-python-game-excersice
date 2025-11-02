import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import random

class JuegoMemoriaAvanzado(tk.Tk):
    
    def __init__(self):
        super().__init__()
        
        # --- Configuración de la Ventana Principal ---
        #Nombre de la ventana
        self.title("Memoria Geométrica")
        
        # --- FIX 1: Ventana más alta para que quepa el Nivel 3 ---
        self.geometry("500x550") # Era 500x450
        
        self.resizable(False, False)
        
        #Cambiamos el color de fondo principal de la pantalla princiapal
        self.default_bg = "#5CFF5C" # Celeste (LightCyan)
        self.configure(bg=self.default_bg)
        
        self.lista_colores_preguntas = [
            "#E28282", "#68DE68", "#57AFFB", 
            "#FFFF64", "#5E5EE3", "#5E94FF", "#FAA550"
        ]
        self.current_question_bg = self.default_bg

        # --- Estilos ---
        self.font_header = ('Arial', 18, 'bold')
        self.font_figura = ('Segoe UI Emoji', 24, 'bold')   
        self.font_normal = ('Arial', 14)
        self.font_timer = ('Arial', 12, 'italic')
        
        # --- Variables del Juego ---
        
        
        #aqui se cambian las figuras
        self.master_lista_figuras = ["🔵", "🟥", "🔺", "⭐", "💚", "🔶"]
        # Nivel 1: 🔵, 🟥, 🔺
        # Nivel 2: 🔵, 🟥, 🔺, ⭐
        # Nivel 3: 🔵, 🟥, 🔺, ⭐, 💚 
        
        self.config_niveles = {
            #aqui cambiamos cuantas preguntas se preguntan por cada nivel y cuantas son necesarias para pasar
            # y cuantas figuras se muestrann 
            1: {'figuras': 3, 'preguntas': 3, 'necesarias': 3},
            2: {'figuras': 4, 'preguntas': 3, 'necesarias': 3},
            3: {'figuras': 5, 'preguntas': 3, 'necesarias': 3},
            4: {'figuras': 6, 'preguntas': 4, 'necesarias': 1}
            #aqui se puede agregar otro nivel
        }
        
        self.current_level = 1
        self.mapa_figuras = {}
        self.figuras_nivel_actual = []
        self.puntuacion_nivel = 0
        self.pregunta_actual_num = 0
        self.respuesta_correcta_actual = 0
        
        self.frame_actual = None
        
        self.mostrar_pantalla_aprendizaje()

    def preparar_juego_nivel(self):
        """Prepara las variables para el nivel actual."""
        config = self.config_niveles[self.current_level]
        num_fig = config['figuras']
        self.puntuacion_nivel = 0
        self.pregunta_actual_num = 0
        self.figuras_nivel_actual = self.master_lista_figuras[:num_fig]
        # cambiar el rango de numerosx que se muestra en las figuras
        numeros = random.sample(range(1, 11), num_fig)
        self.mapa_figuras = dict(zip(self.figuras_nivel_actual, numeros))

    def limpiar_pantalla(self):
        """Destruye el frame actual."""
        if self.frame_actual:
            self.frame_actual.destroy()

    # --- PANTALLA 1: APRENDIZAJE ---
    def mostrar_pantalla_aprendizaje(self):
        self.limpiar_pantalla()
        self.preparar_juego_nivel()
        
        self.frame_actual = tk.Frame(self, bg=self.default_bg, padx=20, pady=20)
        self.frame_actual.pack(fill='both', expand=True)
        
        tk.Label(self.frame_actual, text=f"--- NIVEL {self.current_level} ---", 
                 font=self.font_header, bg=self.default_bg).pack(pady=10)
        tk.Label(self.frame_actual, text="🧠 ¡Memoriza los Números! 🧠", 
                 font=self.font_normal, bg=self.default_bg).pack(pady=5)
        
        frame_figuras = tk.Frame(self.frame_actual, bg=self.default_bg)
        frame_figuras.pack(pady=15)
        
        for emoji, numero in self.mapa_figuras.items():
            tk.Label(frame_figuras, text=f"{emoji}  =  {numero}", 
                     font=self.font_figura, bg=self.default_bg, padx=20).pack()
        
        self.label_timer = tk.Label(self.frame_actual, text="Tienes 10 segundos...", 
                                    font=self.font_timer, bg=self.default_bg)
        self.label_timer.pack(pady=20)
        
        #Darle mas o menos tiempo al jugar para memorizar
        self.countdown(10)

    def countdown(self, segundos):
        if segundos > 0:
            # Asegurarnos que el label exista antes de configurarlo
            if self.label_timer and self.label_timer.winfo_exists():
                self.label_timer.config(text=f"Tiempo restante: {segundos} segundos...")
                self.after(1000, self.countdown, segundos - 1)
        else:
            self.mostrar_pantalla_juego()

    # --- PANTALLA 2: JUEGO / PREGUNTAS ---
    def mostrar_pantalla_juego(self):
        self.limpiar_pantalla()
        
        self.frame_actual = tk.Frame(self, padx=20, pady=20) 
        self.frame_actual.pack(fill='both', expand=True)
        
        self.label_info_pregunta = tk.Label(self.frame_actual, text="", 
                                            font=self.font_normal)
        self.label_info_pregunta.pack(pady=10)
        
        self.label_pregunta = tk.Label(self.frame_actual, text="", 
                                       font=self.font_figura)
        self.label_pregunta.pack(pady=40)
        
        self.entry_respuesta = ttk.Entry(self.frame_actual, font=('Arial', 20), 
                                         width=8, justify='center')
        self.entry_respuesta.pack(pady=10)
        self.entry_respuesta.focus_set() 
        
        self.boton_enviar = ttk.Button(self.frame_actual, text="Enviar Respuesta", 
                                       command=self.verificar_respuesta)
        self.boton_enviar.pack(pady=20)
        
        self.bind('<Return>', lambda event: self.verificar_respuesta())

        self.siguiente_pregunta()

    def siguiente_pregunta(self):
        """Prepara la siguiente pregunta O evalúa el fin de nivel."""
        
        config = self.config_niveles[self.current_level]
        
        if self.pregunta_actual_num >= config['preguntas']:
            self.unbind('<Return>')
            self.evaluar_fin_de_nivel()
            return
            
        self.current_question_bg = random.choice(self.lista_colores_preguntas)
        self.frame_actual.configure(bg=self.current_question_bg)
        for widget in self.frame_actual.winfo_children():
            if isinstance(widget, tk.Label):
                widget.configure(bg=self.current_question_bg)

        figura1_emoji, figura2_emoji = random.sample(self.figuras_nivel_actual, 2)
        #cambiar las  operaciones agregar o quitar
        operacion_simbolo = random.choice(['+', '-', 'x'])
        
        num1 = self.mapa_figuras[figura1_emoji]
        num2 = self.mapa_figuras[figura2_emoji]
        
        if operacion_simbolo == '+':
            self.respuesta_correcta_actual = num1 + num2
            pregunta_texto = f"¿Cuánto es {figura1_emoji} + {figura2_emoji}?"
        elif operacion_simbolo == '-':
            if num1 < num2:
                num1, num2 = num2, num1
                figura1_emoji, figura2_emoji = figura2_emoji, figura1_emoji
            self.respuesta_correcta_actual = num1 - num2
            pregunta_texto = f"¿Cuánto es {figura1_emoji} - {figura2_emoji}?"
        else: # Multiplicación
            self.respuesta_correcta_actual = num1 * num2
            pregunta_texto = f"¿Cuánto es {figura1_emoji} x {figura2_emoji}?"

        self.label_info_pregunta.config(text=f"Nivel {self.current_level} | Pregunta {self.pregunta_actual_num + 1} de {config['preguntas']}")
        self.label_pregunta.config(text=pregunta_texto)
        self.entry_respuesta.delete(0, 'end')

    def verificar_respuesta(self):
        """Comprueba la respuesta y llama a la función de flasheo."""
        try:
            respuesta_usuario = int(self.entry_respuesta.get())
            if respuesta_usuario == self.respuesta_correcta_actual:
                self.puntuacion_nivel += 1
                self.flash_then_proceed('#4CFF4C', True) # Verde brillante
            else:
                self.flash_then_proceed('#FF4C4C', False) # Rojo brillante
        except ValueError:
            messagebox.showerror("Error", "Por favor, introduce solo un número.")

    def flash_then_proceed(self, color, es_correcto):
        """Flashea la pantalla y luego llama a revertir y mostrar mensaje."""
        
        self.boton_enviar.config(state='disabled')
        self.unbind('<Return>')
        
        self.frame_actual.configure(bg=color)
        for widget in self.frame_actual.winfo_children():
            if isinstance(widget, (tk.Label, tk.Frame)):
                widget.configure(bg=color)
        
        self.after(300, self.revert_and_show_message, es_correcto)

    def revert_and_show_message(self, es_correcto):
        """Revierte el color y muestra el mensaje/pasa a la siguiente pregunta."""
        
        self.frame_actual.configure(bg=self.current_question_bg)
        for widget in self.frame_actual.winfo_children():
            if isinstance(widget, (tk.Label, tk.Frame)):
                widget.configure(bg=self.current_question_bg)
        
        if es_correcto:
            messagebox.showinfo("¡Correcto!", "¡Respuesta Correcta! 🎉")
        else:
            messagebox.showwarning("Incorrecto", f"Respuesta incorrecta 😥\nLa respuesta era {self.respuesta_correcta_actual}.")
        
        self.boton_enviar.config(state='normal')
        self.bind('<Return>', lambda event: self.verificar_respuesta())
        self.entry_respuesta.focus_set()

        self.pregunta_actual_num += 1
        self.siguiente_pregunta()

    # --- PANTALLAS DE RESULTADOS ---
    def evaluar_fin_de_nivel(self):
        """Comprueba si el jugador pasa de nivel."""
        config = self.config_niveles[self.current_level]
        
        if self.puntuacion_nivel == config['necesarias']:
            #Si agregamos un nive mas no hay que olvidarse de cambiar aqui a por ejemplo == 4 como nivel 
            # y hacer que los emojis sean 6 o suficientes dependiendo del nivel
            if self.current_level == 3:
                self.mostrar_pantalla_ganador_final()
            else:
                self.current_level += 1
                messagebox.showinfo("¡Nivel Superado!", 
                                    f"¡Excelente! Acertaste todas.\n¡Pasas al Nivel {self.current_level}!")
                self.mostrar_pantalla_aprendizaje()
        else:
            messagebox.showerror("Nivel Fallido", 
                                 f"Fallaste 😥. Acertaste {self.puntuacion_nivel} de {config['preguntas']}.\n"
                                 f"Necesitabas {config['necesarias']} para pasar.\n\n"
                                 f"¡Intenta el Nivel {self.current_level} de nuevo!")
            self.mostrar_pantalla_aprendizaje()

    def mostrar_pantalla_ganador_final(self):
        """Pantalla de victoria final."""
        self.limpiar_pantalla()
        
        self.frame_actual = tk.Frame(self, bg=self.default_bg, padx=20, pady=20)
        self.frame_actual.pack(fill='both', expand=True)
        
        #Mensaje ganador de ganaste el que se muestra en la pantalla final 
        tk.Label(self.frame_actual, text="🏆 ¡FELICIDADES! 🏆", 
                 font=self.font_header, bg=self.default_bg).pack(pady=20)
        tk.Label(self.frame_actual, text="¡Has completado todos los niveles!", 
                 font=self.font_normal, bg=self.default_bg).pack(pady=10)
        tk.Label(self.frame_actual, text="🧠 ¡Tu memoria es increíble! 🧠", 
                 font=self.font_normal, bg=self.default_bg).pack(pady=30)

        frame_botones = tk.Frame(self.frame_actual, bg=self.default_bg)
        frame_botones.pack(side='bottom', fill='x', pady=20)
        
        ttk.Button(frame_botones, text="Jugar de Nuevo", 
                   command=self.reset_juego_completo).pack(side='left', expand=True, padx=10)
        ttk.Button(frame_botones, text="Salir", 
                   command=self.destroy).pack(side='right', expand=True, padx=10)

    def reset_juego_completo(self):
        """Reinicia el juego desde el Nivel 1."""
        self.current_level = 1
        self.mostrar_pantalla_aprendizaje()


# --- Iniciar la aplicación ---
if __name__ == "__main__":
    app = JuegoMemoriaAvanzado()
    app.mainloop()