from ultralytics import YOLO
import cv2
import csv
import time
from datetime import datetime

model = YOLO('best.pt')

# Configurações de Automação
INTERVALO_GRAVACAO = 3  # Salva os dados a cada 3 segundos
ultima_gravacao = time.time()
arquivo_csv = 'relatorio_automatico.csv'

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success: break

    results = model(frame, conf=0.5, verbose=False)
    
    # Lógica de Acumulo para o Resumo
    dados_do_momento = {"carboidrato": 0, "proteina": 0, "salada": 0}
    tem_comida = False

    for r in results:
        annotated_frame = r.plot()
        for box in r.boxes:
            cls = int(box.cls[0].item())
            nome = model.names[cls]
            w, h = box.xywh[0][2].item(), box.xywh[0][3].item()
            dados_do_momento[nome] += int(w * h)
            tem_comida = True

    # SALVAMENTO AUTOMÁTICO (A cada X segundos, se houver comida)
    tempo_atual = time.time()
    if tem_comida and (tempo_atual - ultima_gravacao > INTERVALO_GRAVACAO):
        with open(arquivo_csv, mode='a', newline='') as file:
            writer = csv.writer(file)
            agora = datetime.now().strftime('%H:%M:%S')
            
            # Salva o resumo do prato atual
            writer.writerow([agora, dados_do_momento['carboidrato'], 
                             dados_do_momento['proteina'], 
                             dados_do_momento['salada']])
            
        print(f"[{agora}] Prato registrado automaticamente!")
        ultima_gravacao = tempo_atual

    cv2.imshow("Automacao Hack Barao", annotated_frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()