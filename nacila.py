from pathlib import Path
import webbrowser

html = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>maaf nacilaaa sayang akuuu</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #ffb6c1, #fff0f5);
    font-family: Georgia, serif;
    color: #880e4f;
    padding: 20px;
}

.card {
    width: 100%;
    max-width: 650px;
    background: #fff8fa;
    border-radius: 25px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 10px 30px #c2185b33;
}

h1 {
    color: #c2185b;
    font-size: 28px;
}

.heart {
    font-size: 75px;
    animation: detak 1s infinite;
}

@keyframes detak {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.2); }
}

button {
    background: #e91e63;
    color: white;
    border: none;
    border-radius: 30px;
    padding: 15px 25px;
    font-size: 18px;
    cursor: pointer;
}

#pesan {
    white-space: pre-wrap;
    text-align: left;
    font-size: 17px;
    line-height: 1.8;
}

#penutup {
    color: #c2185b;
    font-size: 22px;
    margin-top: 20px;
}

[hidden] {
    display: none !important;
}
</style>
</head>

<body>
<div class="card">
    <h1>maaf nacilaaa sayang akuuu</h1>
    <div class="heart">❤️</div>

    <p id="intro">ada sedikit pesan buat kamu, sayanggg...</p>

    <button id="tombol" onclick="bukaSurat()">
        💌 buka surat ini
    </button>

    <div id="pesan"></div>
    <div id="penutup"></div>
</div>

<script>
const surat = `maaf sayang, aku bnr bnr minta maaf atas apa yang terjadi tadi malam dan hari sebelumnya. mungkin kita sama sama capek atas apa yang terjadi pada masing masing.

gada yang membenarkan atau menyalahkan atas apapun dan masing masing dari diri kita, bukan bermaksud membenarkan atau menyalahkan tindakan saya, but mungkin bisa menjadi evaluasi buat kita berdua.

mungkin kamu muak atas maaf, maaf, maaf, dan maaf dariku, but gada kata yg pantas selain maaf yang terucap untuk ini. so, aku bener bener minta maaf atas apa yang terjadi...

yea.... selamat pagi dan mohon maaf sayang atas apa yang terjadi, sekali lagi mohon maaf

terimakasih sudah menyempatkan untuk membaca ini, semoga harimu selalu disertai keberkahan. selamat natal dan mohon maaf....`;

let i = 0;

function bukaSurat() {
    document.getElementById("tombol").hidden = true;
    document.getElementById("intro").hidden = true;
    mengetik();
}

function mengetik() {
    if (i < surat.length) {
        document.getElementById("pesan").textContent += surat[i];
        i++;
        setTimeout(mengetik, 25);
    } else {
        document.getElementById("penutup").textContent =
            "maaf yaa sayang akuuu ♡";
    }
}
</script>
</body>
</html>
"""

# membuat file HTML di folder yang sama
lokasi = Path(__file__).resolve().parent / "index.html"
lokasi.write_text(html, encoding="utf-8")

print("file berhasil dibuat!")
print("lokasi file:", lokasi)

# membuka surat di browser
webbrowser.open(lokasi.as_uri())
