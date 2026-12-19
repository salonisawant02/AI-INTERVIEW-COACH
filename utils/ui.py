def load_css():
    with open("utils/styles.css") as f:
        return f"<style>{f.read()}</style>"