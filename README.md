# 🖱️ AI Virtual Mouse (Gesture Controlled)

<div align="center">
  <a href="#-english">🇺🇸 <strong>English</strong></a> | 
  <a href="#-türkçe">🇹🇷 <strong>Türkçe</strong></a>
</div>

<div align="center">
  <br>
</div>

---

<a name="-english"></a>
## 🇺🇸 English

**AI Virtual Mouse** is a Human-Computer Interaction (HCI) project that allows you to control your computer's mouse cursor using hand gestures. By utilizing **Computer Vision** and **Hand Tracking** technologies, it eliminates the need for a physical mouse.

### 🌟 Key Features
* **Hand Tracking:** Uses Google's MediaPipe to detect hand landmarks in real-time.
* **Cursor Control:** Move the cursor by pointing your index finger.
* **Clicking Mechanism:** Perform a "Left Click" by bringing your index and middle fingers together.
* **Smoothening:** Advanced algorithm to prevent cursor shaking and ensure smooth movement.
* **Frame Reduction:** Controls the mouse within a smaller screen area for better ergonomics (less arm movement).

### 🛠 Tech Stack
* **Python** (Core Logic)
* **OpenCV** (Image Processing)
* **MediaPipe** (Hand Detection Model)
* **PyAutoGUI** (System Mouse Control)

### 🚀 Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/emreefeyuksel/AI-Virtual-Mouse.git](https://github.com/emreefeyuksel/AI-Virtual-Mouse.git)
    cd AI-Virtual-Mouse
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application:**
    ```bash
    python virtual_mouse.py
    ```

### 🎮 Gesture Guide
| Gesture | Action | Description |
| :--- | :--- | :--- |
| **Index Finger Up** ☝️ | **Move Cursor** | The mouse cursor follows the tip of your index finger. |
| **Index + Middle Up** ✌️ | **Click Mode** | Prepare to click. (Bring fingers together to click). |
| **Pinch (Index + Middle)** 🤏 | **Left Click** | When the distance between fingers is short, a click is performed. |

---

<a name="-türkçe"></a>
## 🇹🇷 Türkçe

**AI Virtual Mouse**, el hareketlerinizi kullanarak bilgisayar faresini yönetmenizi sağlayan bir İnsan-Bilgisayar Etkileşimi (HCI) projesidir. **Bilgisayarlı Görü (Computer Vision)** teknolojisi sayesinde fiziksel bir fareye ihtiyaç duymadan bilgisayarınızı kontrol edebilirsiniz.

### 🌟 Temel Özellikler
* **El Takibi:** Gerçek zamanlı el tespiti için Google MediaPipe kullanılır.
* **İmleç Kontrolü:** İşaret parmağınızı hareket ettirerek fareyi yönetin.
* **Tıklama Mekanizması:** İşaret ve orta parmağınızı birleştirerek "Sol Tık" yapın.
* **Yumuşatma (Smoothening):** İmleç titremesini önleyen ve daha akıcı bir hareket sağlayan özel algoritma.
* **Çerçeve Daraltma:** Kolunuzu çok yormamanız için fare kontrolünü ekranın belirli bir alanına odaklar.

### 🛠 Kullanılan Teknolojiler
* **Python**
* **OpenCV** (Görüntü İşleme)
* **MediaPipe** (El Takip Modeli)
* **PyAutoGUI** (Fare Otomasyonu)

### 🚀 Kurulum ve Kullanım

1.  **Projeyi indirin:**
    ```bash
    git clone [https://github.com/emreefeyuksel/AI-Virtual-Mouse.git](https://github.com/emreefeyuksel/AI-Virtual-Mouse.git)
    cd AI-Virtual-Mouse
    ```

2.  **Gerekli kütüphaneleri yükleyin:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Uygulamayı başlatın:**
    ```bash
    python virtual_mouse.py
    ```

### 🎮 Hareket Rehberi
| Hareket | Eylem | Açıklama |
| :--- | :--- | :--- |
| **İşaret Parmağı Havada** ☝️ | **İmleç Hareketi** | Fare imleci parmağınızın ucunu takip eder. |
| **İşaret + Orta Parmak** ✌️ | **Tıklama Modu** | Tıklamaya hazırdır. |
| **Parmakları Birleştirme** 🤏 | **Sol Tık** | İki parmak birbirine değdiğinde tıklama işlemi gerçekleşir. |

---
<div align="center">
  Developed by <a href="https://github.com/emreefeyuksel">Emre Efe Yüksel</a>
</div>
