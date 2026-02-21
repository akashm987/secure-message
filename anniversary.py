import streamlit as st
import streamlit.components.v1 as components

# 1. Hide Streamlit's default menus and headers for a clean terminal look
st.set_page_config(page_title="Secure Connection", layout="wide", initial_sidebar_state="collapsed")
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# 2. Your Hacker Terminal HTML/JS Code
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Secure Connection</title>
    <style>
        body {
            background-color: #0c0c0c;
            color: #00ff00;
            font-family: 'Courier New', Courier, monospace;
            padding: 20px;
            margin: 0;
            font-size: 16px;
            line-height: 1.5;
            overflow: hidden; /* Prevents double scrollbars */
        }
        #terminal {
            white-space: pre-wrap;
        }
        .cursor {
            display: inline-block;
            width: 10px;
            height: 1.2em;
            background-color: #00ff00;
            vertical-align: middle;
            animation: blink 1s step-end infinite;
        }
        @keyframes blink { 50% { opacity: 0; } }
    </style>
</head>
<body>
    <div id="terminal"></div><span class="cursor"></span>

    <script>
        const terminal = document.getElementById('terminal');
        const delay = (ms) => new Promise(resolve => setTimeout(resolve, ms));

        function printLine(text) {
            terminal.innerHTML += text + "<br>";
            window.scrollTo(0, document.body.scrollHeight);
        }

        function appendText(text) {
            terminal.innerHTML += text;
            window.scrollTo(0, document.body.scrollHeight);
        }

        function replaceLastLine(text) {
            const lines = terminal.innerHTML.split("<br>");
            lines[lines.length - 1] = text;
            terminal.innerHTML = lines.join("<br>");
            window.scrollTo(0, document.body.scrollHeight);
        }

        async function slowPrint(text, ms = 50) {
            const chars = Array.from(text); 
            for (let char of chars) {
                appendText(char);
                await delay(ms);
            }
            printLine("");
        }

        async function decryptEffect(targetText) {
            const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*!";
            const targetChars = Array.from(targetText);
            
            printLine("Decrypting: ");
            
            let currentStr = "";
            for (let i = 0; i < targetChars.length; i++) {
                if (targetChars[i] === ' ') {
                    currentStr += ' ';
                    replaceLastLine("Decrypting: " + currentStr);
                    continue;
                }
                
                for (let j = 0; j < 5; j++) {
                    const randomChar = chars[Math.floor(Math.random() * chars.length)];
                    replaceLastLine("Decrypting: " + currentStr + randomChar);
                    await delay(20);
                }
                currentStr += targetChars[i];
                replaceLastLine("Decrypting: " + currentStr);
            }
            printLine("");
        }

        async function runSequence() {
            await delay(500);
            printLine("");
            printLine("--- INITIATING SECURE CONNECTION ---");
            await delay(1000);
            printLine("Bypassing firewall... SUCCESS");
            await delay(500);
            printLine("Locating classified files... SUCCESS");
            printLine("");
            await delay(1000);

            await decryptEffect("HAPPY ANNIVERSARY BABYYYYY 😘😘😘😘😘😘");
            printLine("----------------------------------------");
            await delay(1000);

            printLine("");
            await slowPrint("File 01: 'The Truth'", 50);
            await slowPrint("Loading...", 100);
            printLine("");
            await slowPrint("I wanted to make something different this time.", 60);
            await slowPrint("No standard pages, no store-bought cards.", 60);
            await slowPrint("Just a secure, encrypted message to tell you...", 60);
            await delay(500);
            await slowPrint("I love you more than words can say! ❤️❤️❤️", 80);
            await delay(500);
            await slowPrint("I LOVE YOU SOOO MUCH BABUU 😘🫂❤️🧿", 90);
            printLine("");
        }

        runSequence();
    </script>
</body>
</html>
"""

# 3. Render the HTML block inside the Streamlit app
components.html(html_code, height=800, scrolling=True)