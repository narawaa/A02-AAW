Nama: Nashwa Ghania<br/>
NPM: 2306241770

### Demonstrasi Event

Sistem ini menggunakan RabbitMQ sebagai message broker untuk menghubungkan producer dan consumer. Producer mengirim event ke RabbitMQ, kemudian event tersebut disimpan dalam sebuah queue. Consumer akan melakukan listening pada queue tersebut dan memproses event yang masuk secara real-time.

#### 1. Menjalankan Consumer

Consumer dijalankan terlebih dahulu untuk menunggu event yang masuk.

![image-1](/images/image-1.png)

Consumer akan terus mendengarkan queue dan siap memproses event yang dikirim oleh producer.

#### 2. Mengirim Event dengan Producer

Producer digunakan untuk mengirim event ke RabbitMQ.

![image-2](/images/image-2.png)

Event yang dikirim oleh producer akan disimpan terlebih dahulu oleh RabbitMQ di dalam queue.

#### 3. Event Diproses oleh Consumer

Ketika event masuk ke queue, consumer yang sedang listening akan langsung menerima dan memproses event tersebut.

![image-3](/images/image-3.png)

### Mekanisme Komunikasi Asynchronous

Pada sistem ini komunikasi antara producer dan consumer bersifat asynchronous. Producer hanya mengirim event ke RabbitMQ tanpa perlu menunggu consumer memproses event tersebut. RabbitMQ akan menyimpan event di queue sampai consumer mengambil dan memprosesnya.

![image-4](/images/image-4.png)<br/>
![image-5](/images/image-5.png)

### Perbedaan dengan Request–Response

Pada komunikasi request–response, client harus menunggu server memberikan response sebelum melanjutkan proses berikutnya. Sedangkan pada event-driven, producer hanya mengirim event ke message broker dan tidak perlu menunggu consumer. Consumer akan memproses event tersebut secara terpisah ketika event tersedia di queue.
