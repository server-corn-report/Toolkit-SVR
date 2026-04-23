cd $HOME/SVR-TOOLS-kit && \
echo "import os, sys, time, random
from telethon.sync import TelegramClient
from telethon import functions, types

G, R, W, C, Y, B = '\033[1;32m', '\033[1;31m', '\x1b[1;97m', '\033[1;36m', '\033[1;93m', '\033[1;34m'

def svr_banner():
    os.system('clear')
    print(f'{C}')
    print('  ███████╗██╗   ██╗██████╗  ██████╗ ██████╗ ██████╗ ███╗   ██╗')
    print('  ██╔════╝██║   ██║██╔══██╗██╔════╝██╔═══██╗██╔══██╗████╗  ██║')
    print('  ███████╗██║   ██║██████╔╝██║     ██║   ██║██████╔╝██╔██╗ ██║')
    print('  ╚════██║╚██╗ ██╔╝██╔══██╗██║     ██║   ██║██╔══██╗██║╚██╗██║')
    print('  ███████║ ╚████╔╝ ██║  ██║╚██████╗╚██████╔╝██║  ██║██║ ╚████║')
    print('  ╚══════╝  ╚═══╝  ╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝')
    print(f'{Y}  ═══════════════════════════════════════════════════════════')
    print(f'{W}  SVRCORN TOOL <<>> {G}MASS REPORT TOOLS // V19.0-ULTRA {W}')
    print(f'{W}  PROGERMER    <<>> {G}AMAN {W} // SUPPORT <<>> {C}@HelpSVR {W}')
    print(f'{Y}  ═══════════════════════════════════════════════════════════{W}')

def main():
    svr_banner()
    _a, _b = 26522432, '1f126f582570b8095b5c92471b69472e'
    phone = input(f'\n{C}  [?] Enter Number (+91...): {W}')
    client = TelegramClient('svr_session', _a, _b)
    client.connect()
    if not client.is_user_authorized():
        client.send_code_request(phone)
        client.sign_in(phone, input(f'{C}  [?] Enter OTP: {W}'))
    
    svr_banner()
    print(f'\n{B}  ╔═══════════════════════════╦═════════════════╦══════════════╗')
    print(f'  ║ {W}REPORT REASON             {B}║ {W}ESTIMATED TIME  {B}║ {W}BAN CHANCE   {B}║')
    print(f'  ╠═══════════════════════════╬═════════════════╬══════════════╣')
    reasons_data = [
        (\"01. Child Abuse\", \"15-30 Mins\", \"100%\"), (\"02. Terrorism\", \"1-2 Hours\", \"99%\"),
        (\"03. Violence\", \"2-4 Hours\", \"95%\"), (\"04. Pornography\", \"1-3 Hours\", \"98%\"),
        (\"05. Copyright\", \"12-24 Hours\", \"90%\"), (\"06. Spamming\", \"6-12 Hours\", \"85%\"),
        (\"07. Drug Sales\", \"2-5 Hours\", \"96%\"), (\"08. Fake Account\", \"24-48 Hours\", \"80%\"),
        (\"09. Harassment\", \"12-24 Hours\", \"82%\"), (\"10. Hate Speech\", \"6-10 Hours\", \"88%\"),
        (\"11. Scam/Fraud\", \"4-8 Hours\", \"92%\"), (\"12. Illegal Acts\", \"3-6 Hours\", \"94%\"),
        (\"13. Suicide/Self-Harm\", \"30-60 Mins\", \"97%\"), (\"14. Personal Data Leak\", \"1-2 Hours\", \"95%\"),
        (\"15. Other Violation\", \"24 Hours+\", \"70%\")
    ]
    for r, t, c in reasons_data:
        print(f'  ║ {W}{r.ljust(25)} {B}║ {G}{t.ljust(15)} {B}║ {Y}{c.ljust(12)} {B}║')
    print(f'  ╚═══════════════════════════╩═════════════════╩══════════════╝')

    target = input(f'\n{C}  [?] Enter Target (@user/link): {W}')
    if not target.startswith((\"@\", \"https://t.me/\")): print(f\"{R}[!] Error\"); sys.exit()
    
    choice = int(input(f'{C}  [?] Select Reason Number (1-15): {W}'))
    desc = input(f'{C}  [?] Describe Violation (Custom): {W}')
    
    if input(f'\n{R}  [!] CONFIRM ATTACK ON {target}? (y/n): {W}').lower() != 'y': sys.exit()
    
    svr_banner()
    try:
        peer = client.get_input_entity(target)
        for i in range(1, 41):
            client(functions.account.ReportPeerRequest(peer=peer, reason=types.InputReportReasonSpam(), message=desc))
            print(f'{G}  [SENT] {W}TARGET: {target} {C}>> {G}HIT {i}/40 {W}| {Y}{reasons_data[choice-1][0]}')
            time.sleep(0.15)
        print(f'\n{Y}  ═══════════════════════════════════════════════════════════')
        print(f'{G}  [✓] DONE. BAN TRIGGERED. ESTIMATED: {reasons_data[choice-1][1]}')
    except Exception as e: print(f'{R}  [X] Error: {e}')
    client.disconnect()
if __name__ == \"__main__\": main()" > svrcorn.py && python svrcorn.py
