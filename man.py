import subprocess
import sys

try:
    import telethon
except ImportError:
    print("[-] جاري تثبيت مكتبة telethon...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "telethon"])
    import telethon

from telethon import TelegramClient, events

# إعدادات الحساب الخاصة بك
API_ID = 37005770
API_HASH = '42ef39aea54dc98632f5cfd0b909ad30'
SESSION_NAME = 'revolt_session'

# القناة المستهدفة التي سيتم نشر الملفات فيها مع التوقيع
TARGET_CHANNEL = '@datarevolit'
CUSTOM_CAPTION = "By: @ReVoltx02"

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

@client.on(events.NewMessage)
async def forward_files(event):
    try:
        # التحقق مما إذا كانت الرسالة الواردة تحتوي على ملف (صيغة، برنامج، فيديو، مستند... إلخ)
        if event.message.file:
            await client.send_file(
                TARGET_CHANNEL, 
                event.message.media, 
                caption=CUSTOM_CAPTION
            )
            print("[+] [نجاح]: تم نقل الملف ونشره في قناتك مع التوقيع بنجاح.")
            
    except Exception as e:
        # تجاوز أي خطأ مؤقت لكي يستمر السكربت بالعمل دون توقف
        pass

with client:
    print("==================================================")
    print("          [🚀] أداة سحب الملفات قيد التشغيل         ")
    print("          [⚡] المطور: @ReVoltx02                   ")
    print("==================================================")
    client.run_until_disconnected()
