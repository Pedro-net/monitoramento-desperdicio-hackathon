from ultralytics import YOLO

def train_model():
    # 1. Carrega o modelo YOLOv8 nano (leve e rápido)
    model = YOLO('yolov8n.pt')

    # 2. Inicia o treinamento
    model.train(
        data='C:/Users/Pedroga/Desktop/IA_HACKATHON/data.yaml', 
        epochs=20,      # 20 voltas no dataset
        imgsz=640,      # Tamanho padrão de imagem
        device='cpu'    # Como você está usando o Ryzen 7, usamos o processador
    )

if __name__ == '__main__':
    train_model()