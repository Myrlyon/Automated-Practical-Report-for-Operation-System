from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "template.docx"
OUT = ROOT / "Result" / "LAPRAK"
EVIDENCE = ROOT / "Result" / "evidence"


MODULES = {
    1: {
        "title": "Perintah Dasar Sistem Operasi Linux",
        "experiment": [
            "Perintah id menampilkan identitas akun dan grup. Pada sesi ini UID dan GID utama bernilai 1000.",
            "date dan cal menampilkan waktu sistem dan kalender; uname menampilkan kernel Linux, sedangkan pwd menunjukkan direktori kerja.",
            "file, ls, dan grep digunakan untuk mengenali tipe file, melihat metadata direktori, dan mencari entri root pada /etc/passwd. Hasil pencarian menunjukkan UID root 0 dan shell /usr/bin/bash.",
            "Latihan perintah yang mengubah profil pengguna atau menghapus file hanya dituliskan sebagai jawaban; tidak dilakukan pada akun sistem."
        ],
        "evidence": "Modul_01/01-perintah-dasar.png",
        "exercises": [
            ("1-2. Informasi user dan perintah dasar", "id menampilkan UID, GID dan grup; hostname nama mesin; uname informasi kernel; w/who sesi aktif; whoami akun efektif; chfn mengubah data finger; finger menampilkan data tersebut. date menampilkan waktu; cal kalender; man manual; clear membersihkan layar; apropos mencari deskripsi; whatis mencari ringkasan tepat."),
            ("3-6. Kalender, manual dan opsi ls", "Kalender setahun: cal -y. Manual cal: man cal. Pencarian manual terkait sort: man -k sort (atau apropos sort). ls -a -l dan ls -al setara: keduanya menampilkan daftar panjang termasuk entri tersembunyi."),
            ("7-8. Daftar /etc", "Tampilkan semua entri: ls -la /etc. Tampilkan metadata lengkap: ls -l /etc."),
            ("9-12. Salin, baca, pindah dan hapus file", "Di direktori latihan: mkdir -p prak1; cp /etc/group tes1; cp tes1 tes2; cp tes1 tes3. Untuk membaca per halaman gunakan less tes1 atau more tes1. Pindahkan: mv tes1 tes2 \"$HOME\". Penghapusan interaktif: rm -i \"$HOME/tes1\" \"$HOME/tes2\" \"$HOME/tes3\".")
        ],
    },
    2: {
        "title": "Operasi Input Output",
        "experiment": [
            "Pipeline sort | uniq -c mengelompokkan data terurut dan menghitung kemunculan: apple 2, pear 1, plum 1.",
            "Operator > membuat atau menimpa file, sedangkan >> menambahkan baris. Isi output.txt yang diuji terdiri atas dua baris.",
            "wc -lwc melaporkan 2 baris, 4 kata, dan 18 byte. Pengalihan stderr menyimpan pesan kegagalan ls pada file terpisah; file error terisi."
        ],
        "evidence": "Modul_02/01-praktikum.png",
        "exercises": [
            ("1-4. Redirection dan pengurutan", "ls -la > baru menyimpan daftar direktori; ls -la /etc/passwd >> baru menambahkan hasil tanpa menimpa. Urutkan dengan sort < baru. Simpan hasilnya dengan sort < baru > baru.urut."),
            ("5. Pengalihan pesan error", "mkdir latihan2 2> rmdirerror.txt; mkdir latihan2 2>> rmdirerror.txt. Perintah kedua gagal karena direktori sudah ada; pesan error masuk ke file."),
            ("6. Here-document", "sort <<'@@@' > kota.urut, masukkan Jakarta, Bandung, Surabaya, Padang, Palembang, Lampung, lalu tutup dengan @@@ pada baris sendiri. Hasil berurutan alfabetis: Bandung, Jakarta, Lampung, Padang, Palembang, Surabaya."),
            ("7-8. Filter", "wc -lwc baru.urut >> baru menambahkan jumlah baris/kata/byte ke baru. Untuk hello.txt, sort | uniq menampilkan baris unik; grep 'dog' hello.txt | grep -v 'cat' hanya menampilkan baris berisi dog tanpa cat.")
        ],
    },
    3: {
        "title": "Operasi File dan Struktur Direktori",
        "experiment": [
            "Di direktori kerja terpisah dibuat file, hard link dan symbolic link. ls -li/stat menunjukkan hard link berbagi inode dan link count 2; symbolic link memiliki inode sendiri dan menunjuk ke copy.txt.",
            "find menelusuri file pada direktori praktikum dan grep menemukan baris beta. Pemeriksaan dilakukan pada area latihan, bukan pada file sistem.",
            "Eksekusi awal bertemu tautan lama pada area data yang sudah tersedia. Percobaan diulang pada direktori khusus m03-laprak dan seluruh tautan terbentuk tanpa konflik."
        ],
        "evidence": "Modul_03/02-clean-workspace-verification.png",
        "exercises": [
            ("1-2. Navigasi", "pwd menampilkan lokasi kerja, cd . tetap di lokasi yang sama, cd .. naik satu tingkat, cd kembali ke HOME, dan cd - kembali ke lokasi sebelumnya. ls -la menampilkan file tersembunyi."),
            ("3-4. Direktori sistem", "Telusuri dengan ls/cd. /proc adalah filesystem virtual yang menyajikan data kernel, bukan kumpulan file biasa. cat /proc/interrupts, devices, cpuinfo, meminfo dan uptime membaca informasi saat ini."),
            ("5-8. HOME dan direktori latihan", "cd ~namauser hanya berfungsi jika akun tersebut ada dan diizinkan. Buat direktori aman dengan mkdir -p \"$HOME/work\" \"$HOME/play\"; hapus direktori kosong memakai rmdir."),
            ("9-10. Salin dan pindah", "cp /etc/passwd \"$HOME/passwd.copy\"; mv \"$HOME/passwd.copy\" \"$HOME/play/\"."),
            ("11-15. TTY dan link", "Gunakan tty untuk mengetahui perangkat terminal. Hard link ke perangkat khusus umumnya ditolak dan tidak dianjurkan. Jangan menyalin ke terminal karena dapat mengirim data ke sesi terminal. Untuk salinan direktori gunakan cp -a play work; hapus hanya direktori uji dengan rm -r -- work.")
        ],
    },
    4: {
        "title": "Proses dan Manajemen Proses (Bagian A)",
        "experiment": [
            "ps menampilkan proses shell dan sleep beserta PID, PPID, status, dan prioritas. PID child berbeda dari shell dan PPID-nya menunjuk ke shell.",
            "pstree memperlihatkan relasi parent-child. Setelah sleep selesai, wait mengembalikan exit status 0.",
            "Peralihan ke tty2 tidak dilakukan karena sesi praktikum ini berjalan melalui terminal yang tersedia."
        ],
        "evidence": "Modul_04/01-praktikum.png",
        "exercises": [
            ("Latihan", "Dokumen sumber Modul 4A tidak memiliki bagian LATIHAN terpisah. Latihan proses/job control dilanjutkan pada Modul 4B (Modul 5 pada berkas yang disediakan).")
        ],
    },
    5: {
        "title": "Proses dan Manajemen Proses (Bagian B)",
        "experiment": [
            "sleep dijalankan di background dengan nice -n 5. jobs menampilkan job aktif, ps menunjukkan nilai NI 5, dan proses berakhir dengan status 0.",
            "Percobaan memeriksa prioritas secara terbatas; proses beban CPU tanpa batas, killall, dan perubahan prioritas root tidak dijalankan pada host."
        ],
        "evidence": "Modul_05/01-praktikum.png",
        "exercises": [
            ("1. Membaca ps -au", "Nama proses, PID, penggunaan CPU dan hubungan parent bersifat dinamis. Ambil dengan ps -eo user,pid,ppid,%cpu,time,comm --sort=-%cpu; telusuri leluhur dengan pstree -sp PID. Daemon dapat dikenali dari layanan sistem seperti systemd, journald atau udevd, bergantung pada distro."),
            ("2. Format ps", "Opsi -f menampilkan format penuh; -j job format; j job-control; l long; s signal; v virtual memory; X register khusus arsitektur lama. Dukungan/kolom dapat berbeda antarimplementasi ps."),
            ("3. Job control", "sleep 5 berjalan di foreground selama lima detik. Untuk uji aman: sleep 15 &, jobs -l, fg %1, Ctrl-Z, bg %1, lalu kill %1. Gunakan PID/job yang dibuat sendiri; jangan gunakan killall pada nama proses umum."),
            ("4. Proses dan hierarki", "ps, w, top, ps -eH, dan ps -fae | grep '[s]leep' menampilkan proses, sesi, hierarki dan pencarian. Proses background yang tidak diabaikan saat logout dapat menerima SIGHUP; perilakunya bergantung pada shell/nohup.")
        ],
    },
    6: {
        "title": "Bekerja dengan Bash Shell (Bagian A)",
        "experiment": [
            "Bash dijalankan dengan HOME sementara dan file rc khusus. Variabel LAPRAK_PROFILE terbaca sebagai loaded; history dapat ditambahkan dan ditampilkan dalam shell uji.",
            "Sesi non-interaktif tanpa TTY memberi peringatan job control. Karena itu hasil ini memverifikasi pemuatan konfigurasi, bukan perilaku login desktop penuh.",
            "File profil sistem dan HOME utama tidak diubah; prompt diuji sebagai lingkungan child."
        ],
        "evidence": "Modul_06/01-praktikum.png",
        "exercises": [
            ("Latihan", "Dokumen sumber Modul 5A tidak mencantumkan bagian LATIHAN terpisah. File startup global tidak diedit; uji profile dilakukan pada HOME sementara.")
        ],
    },
    7: {
        "title": "Bekerja dengan Bash Shell (Bagian B)",
        "experiment": [
            "Script shell dibuat, diberi izin eksekusi, lalu dijalankan dengan argumen practicum; argumen diterima dan dicetak.",
            "Uji alias pertama gagal karena alias didefinisikan dan dipanggil pada baris parse yang sama dalam shell non-interaktif. Perintah diperbaiki agar ekspansi dilakukan setelah definisi; alias-ok muncul.",
            "sleep berjalan sebagai job background dan selesai normal."
        ],
        "evidence": "Modul_07/02-alias-verification.png",
        "exercises": [
            ("1. Profile", "Tambahkan echo pada file profile di HOME uji, bukan /etc/profile. Login shell membaca konfigurasi login; bash interaktif membaca .bashrc sesuai urutan startup."),
            ("2. su", "su namauser mempertahankan lebih banyak lingkungan pemanggil; su - namauser memulai login shell dengan HOME, PATH, dan konfigurasi login milik target."),
            ("3. Logout", "Pesan/sleep pada .bash_logout berjalan saat logout shell login normal. Uji hanya pada file di HOME sementara, karena sleep menunda logout."),
            ("4. History", "HISTSIZE=20 membatasi riwayat sesi. !-5 mengulang perintah kelima dari belakang; !! perintah terakhir; !150 nomor 150; !ls prefix ls; !?ls? mencari substring ls. Navigasi Ctrl-P/Ctrl-N memindahkan pilihan."),
            ("5. Prompt", "PS1='> ' mengubah prompt sesi; escape seperti \\u, \\h, \\w, \\d, \\t, dan \\! menyisipkan user, host, direktori, tanggal, waktu, dan nomor history. Jangan simpan perubahan global tanpa persetujuan."),
            ("6-7. Script dan jobs", "Buat p1.sh/p2.sh/p3.sh, beri chmod +x, jalankan serial atau dengan &, dan gunakan jobs -l, fg %N, bg %N, serta kill PID untuk proses uji yang dibuat sendiri. Loop pencatat waktu sebaiknya diarahkan ke file sementara.")
        ],
    },
    8: {
        "title": "Pemrograman Shell (Bagian A)",
        "experiment": [
            "Script interaktif menerima nama melalui stdin dan mencetak sapaan. Script parameter menampilkan argumen pertama dan jumlah argumen.",
            "Percabangan if membedakan nilai positif dari nilai nol/negatif; masukan uji 7 menghasilkan positif dan 0 menghasilkan bukan-positif.",
            "Percobaan berjalan pada file di area data modul; file sistem tidak diubah."
        ],
        "evidence": "Modul_08/01-praktikum.png",
        "exercises": [
            ("Latihan", "Dokumen sumber Modul 6A tidak mencantumkan bagian LATIHAN terpisah.")
        ],
    },
    9: {
        "title": "Pemrograman Shell (Bagian B)",
        "experiment": [
            "case memilih cabang start. Loop for dan while berjalan tiga iterasi, sedangkan fungsi sum menjumlahkan 4 dan 5 sehingga hasilnya 9.",
            "Hasil memperlihatkan percabangan banyak pilihan, perulangan, dan fungsi shell bekerja pada satu script."
        ],
        "evidence": "Modul_09/01-praktikum.png",
        "exercises": [
            ("1. Script salin.sh", "Validasi jumlah argumen dengan [ \"$#\" -eq 2 ], sumber harus file biasa, tujuan direktori ditolak, dan file tujuan yang sudah ada meminta konfirmasi sebelum cp. Gunakan exit 1 untuk kesalahan; nilai exit negatif tidak valid pada shell POSIX."),
            ("2. checkdir.sh", "Pola: [ \"$#\" -eq 1 ] || exit 1; [ -d \"$1\" ] && ls -ld -- \"$1\" || echo 'bukan direktori'."),
            ("3. pph.sh", "Gunakan tarif marginal: 15% untuk 10.000 pertama, 25% untuk 25.000 berikutnya, dan 35% sisanya. Contoh gaji 60.000 menghasilkan 1.500 + 6.250 + 8.750 = 16.500. Contoh modul menyebut 25% pada lapisan terakhir, bertentangan dengan aturan 35%; jawaban mengikuti aturan tertulis."),
            ("4. myprog.sh", "case \"$1\" in start|stop|status|restart|reload) printf '%s\\n' \"Ini adalah $1\" ;; *) echo 'Usage: myprog.sh {start|stop|status|restart|reload}' >&2; exit 1 ;; esac."),
            ("5. confirm.sh", "Fungsi membaca jawaban setelah mengubahnya ke huruf besar; Y mengembalikan 0, N mengembalikan 1, C mengembalikan 2. Jawaban lain diminta ulang.")
        ],
    },
    10: {
        "title": "Unix System Call dan Manajemen Memori",
        "experiment": [
            "Program C++ memanggil fork; proses child mengeksekusi /bin/echo, sedangkan parent menunggu dengan waitpid. Output child muncul dan parent melaporkan exit=0.",
            "Kompilasi awal memberi warning karena literal newline ditulis sebagai multi-character literal. Literal diperbaiki menjadi '\\n'; verifikasi ulang berjalan tanpa warning.",
            "free dan /proc/meminfo memberi snapshot memori host. Nilainya berubah sesuai beban sistem dan bukan hasil tetap."
        ],
        "evidence": "Modul_10/02-fork-exec-verification.png",
        "exercises": [
            ("1. Variasi fork/exec", "Pada child, ganti execl dengan execlp untuk menjalankan ls -al /etc; cat fork2 dapat dijalankan dengan execlp(\"cat\", \"cat\", \"fork2\", NULL); program lokal gunakan execl(\"./fork2\", \"./fork2\", NULL). Periksa return value dan tangani kegagalan exec."),
            ("2-4. Memori", "dmesg memuat pesan kernel dan statistik memori yang tersedia pada boot/runtime; free menampilkan total, used, free, shared, buff/cache, available dan swap; /proc/meminfo berisi rincian berlabel dalam kB."),
            ("5-6. Snapshot aktual", "Pada saat capture, free -h melaporkan total sekitar 19 GiB, used 16 GiB, available sekitar 2,4 GiB; /proc/meminfo melaporkan MemTotal 20.312.776 kB dan MemAvailable sekitar 2.501.204 kB. Angka berubah setiap saat; ps -o pid,rss,cmd -p PID diperlukan untuk mengukur proses tertentu.")
        ],
    },
    11: {
        "title": "Sistem File dan Izin Akses",
        "experiment": [
            "chmod menghasilkan mode 0644 (rw-r--r--) dengan dua cara, baik octal maupun simbolik.",
            "Dengan umask 077, file baru private.txt memiliki mode 0600. Ini menunjukkan umask menghapus izin dari mode default pembuatan file."
        ],
        "evidence": "Modul_11/01-praktikum.png",
        "exercises": [
            ("1. Tiga cara menghasilkan r--r--r--", "Untuk file uji: chmod 444 berkas; chmod a=r berkas; atau chmod u=r,g=r,o=r berkas. Verifikasi dengan stat -c '%A %a' berkas."),
            ("2-3. Setuid shell", "Instruksi chmod +s pada shell memberi hak istimewa dan berisiko. Tidak dijalankan; jangan mengaktifkan setuid pada /bin/sh. Jika pernah diaktifkan, pulihkan dengan chmod u-s sh lalu hapus salinan uji."),
            ("4-6. Home dan umask", "Mode direktori privat dapat diuji dengan chmod 700 pada direktori uji, lalu dikembalikan ke mode awal. umask 000 memberi izin lebih luas daripada umask 022; file aktual tetap dibatasi oleh mode dasar aplikasi. cat -u dan tail -f dapat diuji hanya pada file sementara, bukan HOME pengguna lain.")
        ],
    },
    12: {
        "title": "Manajemen Perangkat Keras",
        "experiment": [
            "ls /dev menampilkan node perangkat, /proc/devices membedakan character dan block device, dan lsblk memperlihatkan disk/partisi yang tersedia.",
            "Root filesystem berada pada device-mapper terenkripsi; tidak terlihat media removable terpasang. Karena itu mount, format floppy, fdisk, fsck dan mke2fs tidak dijalankan."
        ],
        "evidence": "Modul_12/01-praktikum.png",
        "exercises": [
            ("1. /proc/devices", "Output memisahkan Character devices dan Block devices. Daftar lengkap beserta sampel disk diperlihatkan pada bukti; nama driver yang terdaftar bergantung kernel."),
            ("2-3. mtools dan floppy", "Perintah mdir/mmd/mcd/mcopy/mdel/mmove hanya bekerja bila mtools dan media FAT tersedia. Tidak ada floppy pada host ini; operasi tidak dicoba."),
            ("4-5. fdisk, fsck, mke2fs", "Manual dibaca dengan man fdisk, man fsck, man mke2fs. Perintah ini dapat mengubah atau merusak filesystem; percobaan hanya aman pada image/disk virtual khusus setelah backup, bukan device host.")
        ],
    },
    13: {
        "title": "Linux Booting Process",
        "experiment": [
            "ps menunjukkan PID 1 adalah systemd dengan argumen init splash. systemctl get-default mengembalikan graphical.target.",
            "systemd-analyze time menampilkan waktu firmware, loader, kernel dan userspace. Tidak ada perubahan runlevel, reboot, password root, atau bootloader."
        ],
        "evidence": "Modul_13/01-praktikum.png",
        "exercises": [
            ("1. Urutan layanan", "Pada systemd, gunakan systemctl list-dependencies graphical.target dan systemctl status nama.service. Urutan legacy runlevel 5 pada modul lama tidak selalu berlaku; unit dan dependensi aktual distro menjadi sumber kebenaran."),
            ("2. Password root", "Perubahan password root pada single-user mode tidak dilakukan; instruksi password tetap merupakan kredensial dan tidak diperlukan untuk laporan ini."),
            ("3-4. service dan chkconfig", "service adalah utilitas kompatibilitas untuk mengelola layanan; pada systemd gunakan systemctl status/start/stop nama.service. chkconfig mengatur layanan legacy saat boot; padanannya systemctl enable/disable nama.service.")
        ],
    },
    14: {
        "title": "Manajemen User dan Group",
        "experiment": [
            "/etc/passwd dan /etc/group dibaca untuk melihat field akun, UID, home, shell, GID dan anggota grup. id menampilkan identitas serta grup aktif.",
            "Tidak ada user, grup, password, atau home host yang dibuat, diubah, maupun dihapus. Operasi admin sebaiknya dilakukan di VM latihan."
        ],
        "evidence": "Modul_14/01-praktikum.png",
        "exercises": [
            ("1-3. Group dan akun", "Di VM uji, buat group parent, children, soho dengan groupadd; buat akun dengan useradd -m -G group namauser; verifikasi getent group dan getent passwd. Pemetaan anggota harus mengikuti tabel di modul."),
            ("4-6. Password dan keanggotaan", "Password diatur oleh root dengan passwd namauser atau oleh pemilik akun melalui passwd. Keanggotaan dilihat dengan id namauser dan groups namauser."),
            ("7. Hapus akun", "Akun 'Accounts' dan 'Sales' pada instruksi ambigu karena dicantumkan di kolom Soho sebagai anggota, bukan sebagai username. Konfirmasi username sebelum userdel; tindakan ini tidak dijalankan.")
        ],
    },
    15: {
        "title": "Manajemen Aplikasi",
        "experiment": [
            "tar membuat arsip sample.tar berisi readme.txt; daftar arsip diperiksa dengan tar -tf.",
            "gzip mengompresi arsip dan gzip -t menyatakan integritas OK. Pada host Arch Linux, rpm tidak terpasang sehingga query/penghapusan paket RPM tidak dilakukan."
        ],
        "evidence": "Modul_15/01-praktikum.png",
        "exercises": [
            ("1. Arsip dan kompresi", "Buat file langkah dengan editor: vi Nama.txt. Arsipkan direktori: tar -cf tugas.tar Nama.txt; kompres: gzip tugas.tar sehingga terbentuk tugas.tar.gz. Verifikasi dengan gzip -t tugas.tar.gz dan daftar isi tar -tzf tugas.tar.gz. Contoh arsip dan uji gzip pada praktikum berhasil.")
        ],
    },
}

REPORT_SECTIONS = {
    1: {
        "background": "Linux menyediakan antarmuka baris perintah untuk mengelola akun, memperoleh informasi sistem, dan memanipulasi file. Pemahaman format perintah dan utilitas dasar menjadi landasan untuk praktikum sistem operasi berikutnya.",
        "objectives": ["Memahami format instruksi Linux beserta opsi dan argumennya.", "Menggunakan perintah informasi pengguna, sistem, kalender, manual, serta manipulasi file dan direktori."],
        "theory": ["Perintah shell memiliki bentuk nama-perintah, opsi, dan argumen. Shell membuat proses untuk menjalankan perintah; prompt dan lingkungan kerja bergantung pada sesi pengguna.", "Utilitas seperti id, uname, date, ls, cp, mv, rm, cat, file, dan grep menyediakan operasi dasar. Hak akses dan direktori kerja menentukan objek yang dapat dibaca atau diubah. [1]"],
        "analysis": ["Output id menunjukkan sesi berjalan dengan UID/GID biasa 1000, sedangkan catatan /etc/passwd mengidentifikasi akun root dengan UID 0. date, cal, uname, dan pwd memberi informasi yang sesuai dengan host aktual.", "ls dan file membedakan metadata direktori dan tipe berkas; grep menemukan baris root. Keluaran bersifat spesifik sistem dan waktu, sehingga tidak boleh dianggap tetap untuk semua komputer."],
        "conclusion": "Tujuan pengenalan format perintah dan utilitas dasar tercapai. Operasi baca dan pencarian diverifikasi, sementara pengubahan data akun sistem tidak dilakukan.",
    },
    2: {
        "background": "Program Linux menerima masukan dan menghasilkan keluaran maupun pesan kesalahan. Pengalihan aliran dan pipeline membantu menyusun operasi kecil menjadi pemrosesan data yang efisien.",
        "objectives": ["Membedakan standard input, standard output, dan standard error.", "Menggunakan redirection, append, here-document, pipeline, dan filter."],
        "theory": ["File descriptor standar adalah 0 untuk stdin, 1 untuk stdout, dan 2 untuk stderr. Operator <, >, >>, dan 2> mengarahkan aliran ke sumber atau berkas lain.", "Pipeline | mengirim stdout suatu proses ke stdin proses berikutnya. Filter seperti sort, uniq, grep, dan wc mengubah atau menghitung data yang diterimanya. [1]"],
        "analysis": ["sort | uniq -c menghitung frekuensi setelah pengurutan; apple muncul dua kali, sedangkan pear dan plum masing-masing sekali. Penggunaan > lalu >> mempertahankan dua baris yang diuji.", "wc melaporkan dua baris, empat kata, dan 18 byte. Pengalihan stderr menangkap kegagalan direktori yang sudah ada tanpa mencampurkannya dengan stdout."],
        "conclusion": "Redirection dan pipeline bekerja sesuai fungsi file descriptor. Pemisahan stdout/stderr dan penggunaan append mengendalikan tujuan data tanpa mengubah perilaku filter.",
    },
    3: {
        "background": "Sistem file Linux berbentuk hierarki yang berawal dari root. Kemampuan menavigasi, membuat direktori, dan memahami link penting untuk pengelolaan berkas yang aman.",
        "objectives": ["Menjelaskan organisasi direktori Linux dan menavigasi struktur file.", "Membuat dan memanipulasi file, direktori, hard link, dan symbolic link."],
        "theory": ["Direktori menyimpan pemetaan nama ke inode. Hard link menambah nama yang merujuk inode yang sama; symbolic link adalah berkas khusus yang menyimpan target berupa path.", "Perintah pwd, cd, mkdir, cp, mv, rm, ln, find, file, dan grep membantu navigasi serta pemeriksaan. /proc merupakan filesystem virtual yang menyajikan informasi kernel. [1]"],
        "analysis": ["ls -li dan stat menunjukkan copy.txt dan hard-link.txt berbagi inode serta link count dua, sedangkan symbolic-link.txt memiliki inode dan tipe tersendiri. find dan grep menemukan file serta baris yang dicari.", "Percobaan pertama menemukan tautan lama pada area kerja yang telah ada. Eksekusi ulang di direktori khusus m03-laprak berhasil; skrip dibatasi agar pembuatan ulang tautan aman."],
        "conclusion": "Perbedaan hard link dan symbolic link dapat diverifikasi dari inode, tipe, dan jumlah link. Navigasi dan pencarian dilakukan di area latihan agar file sistem tidak berubah.",
    },
    4: {
        "background": "Sistem operasi menjalankan program sebagai proses dengan identitas dan hubungan parent-child. Pengamatan proses membantu memahami penggunaan CPU, status, dan alur eksekusi.",
        "objectives": ["Mengamati status proses dan atribut PID/PPID.", "Menampilkan hubungan proses parent-child menggunakan ps dan pstree."],
        "theory": ["Setiap proses memiliki PID; proses yang dibuat proses lain memiliki PPID. Proses dapat berada pada status berjalan, tidur, atau menunggu, dan shell dapat menunggu proses child selesai.", "ps menampilkan atribut proses, sedangkan pstree merangkum hierarki parent-child. [1]"],
        "analysis": ["Pada proses sleep, PID child berbeda dari PID shell dan PPID child menunjuk ke shell. pstree memperlihatkan relasi tersebut; wait menerima status keluar 0 setelah sleep berakhir.", "Peralihan ke tty2 tidak dilakukan karena sesi tersedia melalui terminal non-tty. Tidak ada bagian Latihan terpisah pada berkas sumber Modul 4A."],
        "conclusion": "Hubungan parent-child dan status proses berhasil diamati menggunakan proses uji yang singkat. Pemeriksaan dilakukan tanpa mengganggu proses sistem.",
    },
    5: {
        "background": "Proses Linux dapat berjalan di foreground maupun background dan memiliki tingkat prioritas penjadwalan. Job control memungkinkan pengguna memantau dan menghentikan proses miliknya.",
        "objectives": ["Mengelola job foreground/background dan membaca status proses.", "Memahami prioritas nice serta dampaknya terhadap penjadwalan."],
        "theory": ["Job control menggunakan jobs, fg, bg, dan sinyal untuk mengendalikan proses shell. Perintah nice menetapkan nilai nice saat mulai; renice mengubahnya pada proses yang berjalan jika hak akses mengizinkan.", "Nilai nice yang lebih tinggi umumnya memberi prioritas penjadwalan lebih rendah. Perintah kill mengirim sinyal ke PID atau job tertentu. [1]"],
        "analysis": ["sleep dijalankan di background dengan nice -n 5. ps menampilkan NI=5 dan proses berakhir dengan status 0; jobs menampilkan job ketika masih aktif.", "Latihan ps bersifat dinamis. Beban CPU tanpa batas, killall, dan pengubahan prioritas root tidak dijalankan; contoh perintah dibatasi pada proses uji milik sesi."],
        "conclusion": "Job background dan nilai nice dapat diverifikasi tanpa menimbulkan beban sistem. Pemantauan PID aktual diperlukan karena proses dan prioritas berubah dari waktu ke waktu.",
    },
    6: {
        "background": "Bash menyediakan konfigurasi startup, history, prompt, dan job control untuk menyesuaikan interaksi pengguna. Pengujian konfigurasi sebaiknya dilakukan tanpa mengubah profil sistem secara langsung.",
        "objectives": ["Memahami shell dan file konfigurasi Bash.", "Menggunakan history, prompt, dan konfigurasi sesi secara aman."],
        "theory": ["Bash membaca file startup yang berbeda bergantung pada apakah shell login, interaktif, atau non-interaktif. Variabel seperti HISTSIZE dan PS1 memengaruhi riwayat serta tampilan prompt.", "Konfigurasi pada HOME pengguna berbeda dari konfigurasi global /etc/profile. History merupakan daftar perintah sesi dan dapat dipanggil kembali dengan ekspansi history. [1]"],
        "analysis": ["Bash uji membaca file rc pada HOME sementara dan menampilkan variabel LAPRAK_PROFILE=loaded. History dapat ditambahkan serta ditampilkan.", "Peringatan job control muncul karena shell interaktif dijalankan tanpa TTY. Profil global dan HOME utama tidak diubah; hal tersebut membatasi pengujian logout dan prompt desktop."],
        "conclusion": "Pemuatan konfigurasi Bash dan history berhasil diuji dalam HOME sementara. Jenis sesi dan ketersediaan TTY memengaruhi hasil shell interaktif.",
    },
    7: {
        "background": "Script shell menggabungkan perintah untuk mengotomatisasi pekerjaan. Profile, alias, dan job control dapat mempercepat penggunaan shell, tetapi perubahan global perlu dilakukan dengan hati-hati.",
        "objectives": ["Membuat dan menjalankan Bash script dengan argumen.", "Menggunakan alias dan job control serta memahami konfigurasi shell."],
        "theory": ["Interpreter membaca script dari baris pertama yang ditentukan shebang. Parameter posisi seperti $1 membawa argumen, dan bit executable memungkinkan script dijalankan langsung.", "Alias mengganti token perintah pada saat parsing shell; background job dijalankan dengan &, lalu dipantau melalui jobs. File startup menentukan konfigurasi sesi. [1]"],
        "analysis": ["Script menerima argumen practicum dan job sleep berakhir normal. Uji alias awal tidak berkembang karena definisi dan pemanggilan berada pada parse yang sama; pemanggilan setelah definisi diperbaiki menghasilkan alias-ok.", "File profile pengguna dan sistem tidak diubah. Uji interaktif tanpa TTY menghasilkan peringatan job control, sehingga perilaku logout grafis tidak disimulasikan."],
        "conclusion": "Script, argumen, alias, dan job background berhasil diuji. Kesalahan pemanggilan alias teridentifikasi dan diperbaiki, sementara modifikasi profile global dihindari.",
    },
    8: {
        "background": "Pemrograman shell memungkinkan masukan pengguna, pemrosesan argumen, dan pengambilan keputusan otomatis. Komponen tersebut menjadi dasar pembuatan utilitas administrasi sederhana.",
        "objectives": ["Membuat shell script interaktif.", "Menggunakan variabel, parameter posisi, dan konstruksi kondisi."],
        "theory": ["Perintah read menerima masukan standar dan menyimpannya ke variabel. Parameter $1, $2, dan $# menyatakan argumen posisi serta jumlahnya.", "Konstruksi if menguji status perintah atau ekspresi; exit status 0 umumnya berarti berhasil dan nilai bukan nol menandakan kondisi lain. [1]"],
        "analysis": ["Script interaktif menyapa nama yang diberikan; script argumen menampilkan argumen pertama dan jumlah dua argumen. Kondisi menghasilkan positif untuk 7 dan bukan-positif untuk 0.", "Latihan tersendiri tidak dicantumkan dalam berkas sumber Modul 6A; hasil percobaan berasal dari input uji yang direkam."],
        "conclusion": "Pembacaan input, parameter posisi, dan percabangan if bekerja sesuai skenario uji. Perilaku batas dapat diperluas dengan validasi tipe dan jumlah argumen.",
    },
    9: {
        "background": "Konstruksi kontrol shell yang lebih lanjut dibutuhkan untuk menangani banyak pilihan, perulangan, dan fungsi. Pengujian kondisi juga membantu script memberi respons yang tepat pada input.",
        "objectives": ["Menggunakan case, loop, aritmetika, dan fungsi shell.", "Menyusun script dengan validasi input serta status keluar yang konsisten."],
        "theory": ["case/esac memilih cabang berdasarkan pola; for dan while mengulang perintah; fungsi mengelompokkan logika yang dapat dipanggil berulang.", "Test menggunakan operator file dan numerik, sementara status keluar menyampaikan keberhasilan ke proses pemanggil. [1]"],
        "analysis": ["case memilih start, kedua loop menghasilkan tiga iterasi, dan fungsi sum menghasilkan 9 untuk 4+5. Skrip latihan salin memverifikasi penyalinan file; checkdir mengenali direktori.", "Perhitungan pajak untuk 60.000 menghasilkan 16.500 dengan tarif marjinal 15%, 25%, lalu 35%. Contoh pada materi menyebut tarif lapisan terakhir 25%, bertentangan dengan aturan 35%; laporan mengikuti aturan tertulis."],
        "conclusion": "Struktur pemilihan, perulangan, dan fungsi berjalan pada input uji. Validasi argumen dan penanganan kondisi salah mengurangi risiko operasi yang tidak diinginkan.",
    },
    10: {
        "background": "System call menjadi antarmuka program terhadap layanan kernel. fork, exec, dan wait membentuk pola dasar pembuatan serta sinkronisasi proses; pemantauan memori membantu memahami pemakaian sumber daya.",
        "objectives": ["Menggunakan fork, exec, dan wait dalam program Linux.", "Mengamati penggunaan memori melalui utilitas sistem dan /proc."],
        "theory": ["fork membuat proses child; exec mengganti image proses child dengan program lain; wait/waitpid menyinkronkan parent dan mengambil status keluar child.", "free menyajikan ringkasan memori, sedangkan /proc/meminfo memberi nilai kernel yang lebih terperinci. Nilai memori berubah sesuai beban sistem. [1]"],
        "analysis": ["Program berhasil membuat child, menjalankan /bin/echo, dan parent melaporkan exit=0. Warning kompilasi awal berasal dari literal newline yang keliru dan hilang setelah koreksi.", "free dan /proc/meminfo menunjukkan snapshot host dengan total sekitar 19 GiB dan available sekitar 2 GiB pada saat capture. Angka bukan konstanta dan tidak mewakili hasil pada waktu lain."],
        "conclusion": "Urutan fork/exec/wait tervalidasi melalui keluaran child dan status parent. Informasi memori berhasil dibaca, dengan catatan nilainya dinamis.",
    },
    11: {
        "background": "Izin akses mengatur kemampuan pemilik, grup, dan pengguna lain untuk membaca, menulis, atau mengeksekusi file. Pemahaman permission dan umask diperlukan untuk melindungi data.",
        "objectives": ["Membaca atribut file dan permission Linux.", "Mengubah permission dengan chmod serta memahami umask."],
        "theory": ["Mode file mengelompokkan hak akses owner, group, dan others. chmod menerima notasi oktal atau simbolik; misalnya 0644 berarti pemilik dapat membaca/menulis dan pihak lain membaca.", "umask menghilangkan bit izin dari mode dasar ketika file baru dibuat. Bit setuid dapat memberi hak efektif khusus sehingga penggunaannya berisiko. [1]"],
        "analysis": ["chmod numerik dan simbolik menghasilkan mode 0644. Dalam uji terisolasi, umask 077 menghasilkan file mode 0600; home uji mode 0700 hanya dapat diakses pemilik.", "Latihan setuid pada shell tidak dilakukan karena berisiko memberi hak istimewa. File latihan dibuat di direktori sementara, bukan pada HOME atau sistem."],
        "conclusion": "Permission dan umask terbukti memengaruhi akses file baru. Pengaturan hak istimewa berbahaya tidak diterapkan pada sistem host.",
    },
    12: {
        "background": "Linux merepresentasikan perangkat melalui node pada /dev dan menyediakan informasi kernel mengenai driver serta disk. Pengelolaan removable media harus membedakan pemeriksaan aman dari operasi yang dapat menghapus data.",
        "objectives": ["Mengidentifikasi perangkat dan jenis block/character device.", "Memahami mount, unmount, dan risiko operasi format."],
        "theory": ["Character device mengalirkan data per karakter, sedangkan block device mengakses data dalam blok. /proc/devices menampilkan driver yang terdaftar dan lsblk memperlihatkan perangkat blok serta partisinya.", "mount menghubungkan filesystem ke pohon direktori; umount melepasnya. Format atau pemeriksaan filesystem dapat merusak data bila target salah. [1]"],
        "analysis": ["Output /proc/devices menunjukkan kategori character dan block; lsblk mengidentifikasi disk, partisi, dan device-mapper yang memuat root. Host tidak memiliki media removable yang dipasang untuk praktikum.", "Mount, format, fdisk, fsck, dan mke2fs tidak dijalankan pada disk host karena berisiko. Bukti menunjukkan inventarisasi read-only dan batasan perangkat."],
        "conclusion": "Perangkat dan struktur block/character dapat diamati dengan utilitas read-only. Operasi perubahan media ditunda karena tidak tersedia perangkat uji yang aman.",
    },
    13: {
        "background": "Proses boot menginisialisasi perangkat dan memulai layanan sampai sistem siap digunakan. Pemahaman target boot dan layanan membantu administrasi serta pemulihan sistem.",
        "objectives": ["Mengamati proses init dan target boot.", "Memahami pengelolaan layanan dan perbedaan runlevel legacy dengan systemd."],
        "theory": ["Firmware dan bootloader menyerahkan kendali ke kernel; proses init kemudian memulai layanan. Pada sistem modern, systemd mengelola unit dan target, yang menggantikan konsep runlevel pada banyak distribusi.", "systemctl membaca status atau mengubah keadaan unit; perubahan target, reboot, password, dan bootloader dapat mengganggu sistem. [1]"],
        "analysis": ["PID 1 adalah systemd dan target default host adalah graphical.target. systemd-analyze melaporkan durasi firmware, loader, kernel, dan userspace.", "Pemeriksaan dependency target hanya-baca. Perubahan runlevel, reboot, reset password root, dan bootloader tidak dilakukan."],
        "conclusion": "Komponen init dan target default berhasil diamati. Praktikum dibatasi pada pemeriksaan baca-saja untuk menghindari perubahan boot host.",
    },
    14: {
        "background": "Akun dan grup menghubungkan identitas pengguna dengan kepemilikan file serta hak akses. Administrasi user/group perlu dilakukan secara terkontrol karena berdampak pada akses sistem.",
        "objectives": ["Memahami field akun pada /etc/passwd dan grup pada /etc/group.", "Mengetahui alur penambahan, modifikasi, dan penghapusan akun/grup."],
        "theory": ["/etc/passwd menyimpan nama akun, UID, GID, home, dan shell; hash password umumnya berada pada database shadow. /etc/group menyimpan GID serta anggota grup.", "useradd, usermod, userdel, groupadd, groupdel, passwd, id, dan getent digunakan untuk administrasi atau pemeriksaan identitas. Perubahan membutuhkan hak yang sesuai. [1]"],
        "analysis": ["Pembacaan file akun dan grup serta id berhasil menunjukkan field UID/GID, home, shell, dan grup aktif. Perintah getent juga menemukan entri sistem yang diminta.", "Tidak ada akun, grup, password, maupun home host yang diubah. Instruksi penghapusan menyebut 'Accounts' dan 'Sales' sebagai anggota grup, bukan jelas sebagai nama user; konfirmasi diperlukan sebelum penghapusan."],
        "conclusion": "Struktur akun dan grup dapat dianalisis melalui file dan utilitas read-only. Perubahan administratif tidak dilakukan karena memerlukan VM latihan dan klarifikasi nama akun.",
    },
    15: {
        "background": "Manajemen paket membantu memasang, memeriksa, memperbarui, dan menghapus perangkat lunak. Arsip dan kompresi memudahkan pengemasan serta distribusi file.",
        "objectives": ["Memahami query paket RPM dan konsep dependensi.", "Membuat, menampilkan, mengekstrak, serta mengompresi arsip TAR dengan GZIP."],
        "theory": ["RPM menyimpan metadata paket dan relasi dependensi untuk operasi query, install, upgrade, verifikasi, dan remove. Paket manager berbeda antar distribusi; host Arch Linux tidak menggunakan RPM secara default.", "tar menggabungkan banyak file tanpa kompresi; gzip mengompresi satu aliran/berkas. Kombinasi umum .tar.gz dapat diuji dengan gzip -t dan daftar isinya dengan tar -tzf. [1]"],
        "analysis": ["Arsip tar memuat readme.txt dan daftar isi sesuai harapan. gzip -t menyatakan integritas OK dan arsip terkompresi dapat dibaca.", "rpm tidak terpasang pada host Arch Linux, sehingga query dan penghapusan paket tidak dilakukan. Operasi TAR/GZIP dijalankan pada data contoh terisolasi."],
        "conclusion": "Pembuatan dan verifikasi arsip TAR/GZIP berhasil. Bagian RPM tidak dapat diuji pada distribusi ini tanpa lingkungan atau paket RPM yang sesuai.",
    },
}


def set_cell_text(cell, text):
    paragraph = cell.paragraphs[0]
    if paragraph.runs:
        paragraph.runs[0].text = text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(text)


def add_code_paragraph(document, text):
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.left_indent = Inches(0.25)
    paragraph.paragraph_format.space_after = Pt(4)
    run = paragraph.add_run(text)
    run.font.name = "Consolas"
    run.font.size = Pt(9)
    return paragraph


def add_evidence_image(document, number, filename, caption):
    image = EVIDENCE / f"Modul_{number:02d}" / filename
    if not image.is_file():
        return
    picture_paragraph = document.add_paragraph()
    picture_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    width = 5.0 if number == 12 and filename == "process-percobaan.png" else 6.0
    picture_paragraph.add_run().add_picture(str(image), width=Inches(width))
    caption_paragraph = document.add_paragraph(caption)
    caption_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in caption_paragraph.runs:
        run.italic = True
        run.font.size = Pt(9)


def generate(number, data):
    document = Document(TEMPLATE)
    sections = REPORT_SECTIONS[number]
    title = f"MODUL {number:02d}: {data['title']}"

    for paragraph in document.paragraphs:
        if paragraph.text.strip() == "[TITLE]":
            paragraph.text = title
            break

    if document.tables:
        identity = document.tables[0]
        identity_values = [
            "Marlen Edzel Satriani",
            "21116152610042",
            "D4 Teknologi Informasi & Kecerdasan  Artificial - Kelas B",
            "Dr. Ovide Decroly Wisnu Ardhi, S.T., M.Eng",
        ]
        for row, value in zip(identity.rows, identity_values):
            set_cell_text(row.cells[1], ": " + value)

    page_break = next(
        paragraph for paragraph in document.paragraphs
        if paragraph._p.xpath('.//w:br[@w:type="page"]')
    )
    body = document._element.body
    after_break = False
    for child in list(body):
        if child is page_break._p:
            after_break = True
            continue
        if after_break and child.tag != qn("w:sectPr"):
            body.remove(child)

    toc_entries = [
        "I. LATAR BELAKANG",
        "II. TUJUAN PRAKTIKUM",
        "III. DASAR TEORI",
        "IV. PERCOBAAN",
        "V. HASIL PENGUJIAN DAN ANALISIS",
        "VI. KESIMPULAN",
        "VII. DAFTAR PUSTAKA",
    ]
    for entry in toc_entries:
        page_break.insert_paragraph_before(entry)

    document.add_heading("I. LATAR BELAKANG", level=1)
    document.add_paragraph(sections["background"])

    document.add_heading("II. TUJUAN PRAKTIKUM", level=1)
    document.add_paragraph("Tujuan praktikum ini adalah:")
    for objective in sections["objectives"]:
        document.add_paragraph(objective, style="List Bullet")

    document.add_heading("III. DASAR TEORI", level=1)
    for paragraph in sections["theory"]:
        document.add_paragraph(paragraph)

    document.add_heading("IV. PERCOBAAN", level=1)
    document.add_paragraph(
        "Percobaan dan latihan berikut merujuk pada urutan di modul. Screenshot proses menampilkan "
        "perintah yang dijalankan; screenshot hasil memperlihatkan output aktual."
    )
    document.add_heading("4.1 Pelaksanaan Percobaan", level=2)
    for item in data["experiment"]:
        document.add_paragraph(item)

    add_evidence_image(
        document,
        number,
        "process-percobaan.png",
        "Gambar 4.1. Proses perintah percobaan.",
    )
    add_evidence_image(
        document,
        number,
        Path(data["evidence"]).name,
        "Gambar 4.2. Hasil percobaan.",
    )

    document.add_heading("4.2 Latihan", level=2)
    if number not in {4, 6, 8}:
        document.add_paragraph(
            "Bukti berikut memperlihatkan langkah latihan yang dijalankan pada area sementara, "
            "kemudian hasilnya. Langkah yang membutuhkan hak administrator atau perangkat khusus "
            "ditandai dan tidak dijalankan pada host."
        )
        add_evidence_image(
            document,
            number,
            "process-latihan.png",
            "Gambar 4.3. Proses pelaksanaan latihan.",
        )
        add_evidence_image(
            document,
            number,
            "result-latihan.png",
            "Gambar 4.4. Hasil pelaksanaan latihan.",
        )
    for heading, answer in data["exercises"]:
        paragraph = document.add_paragraph()
        paragraph.add_run(heading + " ").bold = True
        if "\n" in answer:
            paragraph.add_run(answer.split("\n", 1)[0])
            add_code_paragraph(document, answer.split("\n", 1)[1])
        else:
            paragraph.add_run(answer)

    document.add_heading("V. HASIL PENGUJIAN DAN ANALISIS", level=1)
    for paragraph in sections["analysis"]:
        document.add_paragraph(paragraph)

    document.add_heading("VI. KESIMPULAN", level=1)
    document.add_paragraph(sections["conclusion"])

    document.add_heading("VII. DAFTAR PUSTAKA", level=1)
    document.add_paragraph(
        f"[1] Materi praktikum yang diberikan. (n.d.). Modul {number}: {data['title']}. "
        f"Berkas Practicum/Modul {number}.md."
    )

    document.core_properties.title = title
    document.core_properties.subject = "Laporan praktikum Sistem Operasi"
    document.core_properties.author = "Marlen Edzel Satriani"
    output = OUT / f"Modul_{number:02d}.docx"
    document.save(output)
    return output


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    outputs = [generate(number, MODULES[number]) for number in range(1, 16)]
    print(f"Generated {len(outputs)} DOCX reports in {OUT}")
    for path in outputs:
        print(path.name)


if __name__ == "__main__":
    main()
