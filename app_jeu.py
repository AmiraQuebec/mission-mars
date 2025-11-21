import streamlit as st
import time

# --- CONFIGURATION ---
st.set_page_config(page_title="Mission Mars Code", page_icon="🚀")

# --- INITIALISATION DES VARIABLES (MÉMOIRE DU JEU) ---
if 'commands' not in st.session_state:
    st.session_state['commands'] = [] # Liste des ordres
if 'robot_pos' not in st.session_state:
    st.session_state['robot_pos'] = [0, 0] # Position [Ligne, Colonne]
if 'game_status' not in st.session_state:
    st.session_state['game_status'] = "playing" # playing, win, lose

# La Carte (0=Vide, 1=Cratère, 2=Cristal)
MAP_SIZE = 5
GRID = [
    [0, 0, 0, 1, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 2]
]

# --- FONCTIONS DU JEU ---

def reset_game():
    """Remet le jeu à zéro"""
    st.session_state['commands'] = []
    st.session_state['robot_pos'] = [0, 0]
    st.session_state['game_status'] = "playing"

def ajouter_commande(cmd):
    """Ajoute une ligne de code à la liste"""
    if st.session_state['game_status'] == "playing":
        st.session_state['commands'].append(cmd)

def executer_programme():
    """Le cœur du jeu : exécute les instructions une par une"""
    pos = st.session_state['robot_pos']
    placeholder = st.empty() # Zone pour l'animation
    
    # On fait une copie pour simuler le mouvement
    current_r, current_c = pos[0], pos[1]
    
    logs = []
    
    for i, cmd in enumerate(st.session_state['commands']):
        # Petite pause pour l'effet dramatique
        time.sleep(0.5)
        
        if cmd == "droite":
            if current_c < MAP_SIZE - 1: current_c += 1
        elif cmd == "gauche":
            if current_c > 0: current_c -= 1
        elif cmd == "bas":
            if current_r < MAP_SIZE - 1: current_r += 1
        elif cmd == "haut":
            if current_r > 0: current_r -= 1
            
        # Vérification Crash ou Victoire
        cell_content = GRID[current_r][current_c]
        
        # Mise à jour visuelle immédiate
        st.session_state['robot_pos'] = [current_r, current_c]
        draw_grid(placeholder) # Redessine la grille
        
        if cell_content == 1: # Cratère
            st.session_state['game_status'] = "lose"
            return
        elif cell_content == 2: # Cristal
            st.session_state['game_status'] = "win"
            return

def draw_grid(container):
    """Dessine la carte visuelle"""
    with container.container():
        html = "<div style='display: grid; grid-template-columns: repeat(5, 50px); gap: 5px; justify-content: center;'>"
        
        for r in range(MAP_SIZE):
            for c in range(MAP_SIZE):
                content = "⬜" # Vide
                if GRID[r][c] == 1: content = "🔥" # Danger
                if GRID[r][c] == 2: content = "💎" # Objectif
                
                # Si le robot est là
                if [r, c] == st.session_state['robot_pos']:
                    if st.session_state['game_status'] == "lose":
                        content = "💥"
                    else:
                        content = "🤖"
                
                html += f"<div style='width:50px; height:50px; display:flex; align-items:center; justify-content:center; background:#eee; font-size:24px; border-radius:5px;'>{content}</div>"
        
        html += "</div>"
        st.markdown(html, unsafe_allow_html=True)

# --- INTERFACE UTILISATEUR ---

st.title("🚀 Mission Mars : Programmation")
st.markdown("Ton but : Écris le programme pour amener le robot 🤖 vers le cristal 💎. Attention au feu 🔥 !")

col1, col2 = st.columns([3, 2])

with col1:
    st.subheader("Carte de Mars")
    grid_placeholder = st.empty()
    draw_grid(grid_placeholder)
    
    # Affichage du résultat final
    if st.session_state['game_status'] == "win":
        st.success("MISSION RÉUSSIE ! Tu as trouvé le cristal !")
        st.balloons()
    elif st.session_state['game_status'] == "lose":
        st.error("ALERTE ! Le robot est tombé dans un cratère.")

with col2:
    st.subheader("💻 Console de Commande")
    
    # Boutons de contrôle
    c1, c2, c3, c4 = st.columns(4)
    if c1.button("⬆️"): ajouter_commande("haut")
    if c2.button("⬇️"): ajouter_commande("bas")
    if c3.button("⬅️"): ajouter_commande("gauche")
    if c4.button("➡️"): ajouter_commande("droite")
    
    st.divider()
    
    # Affichage du programme
    st.write("📜 **Ton programme actuel :**")
    
    # On affiche le code comme dans un vrai éditeur
    code_display = ""
    for i, cmd in enumerate(st.session_state['commands']):
        if cmd == "haut": code_display += f"{i+1}. robot.move_up()\n"
        if cmd == "bas": code_display += f"{i+1}. robot.move_down()\n"
        if cmd == "gauche": code_display += f"{i+1}. robot.move_left()\n"
        if cmd == "droite": code_display += f"{i+1}. robot.move_right()\n"
        
    st.code(code_display if code_display else "# En attente d'instructions...", language="python")
    
    st.divider()
    
    # Boutons d'action
    b1, b2 = st.columns(2)
    if b1.button("▶️ LANCER LE CODE", type="primary"):
        if len(st.session_state['commands']) > 0:
            executer_programme()
        else:
            st.warning("Ajoute des commandes d'abord !")
            
    if b2.button("🗑️ Réinitialiser"):
        reset_game()
        st.rerun()