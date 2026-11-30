
import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

os.makedirs("knowledge_base", exist_ok=True)

documents = {
    "vpn_guide": {
        "title": "VPN Troubleshooting Guide",
        "content": [
            "Issue: VPN is not connecting.",
            "1. Check your internet connection.",
            "2. Verify your VPN username and credentials.",
            "3. Restart the VPN application.",
            "4. Verify the VPN server address.",
            "5. Check whether your VPN client is updated.",
            "6. Contact IT support if the problem continues."
        ]
    },

    "password_guide": {
        "title": "Password Reset Guide",
        "content": [
            "Issue: Forgotten password or locked account.",
            "1. Open the organization's password reset portal.",
            "2. Enter your registered email address.",
            "3. Complete the identity verification process.",
            "4. Create a strong new password.",
            "5. Log in using the new password.",
            "6. Contact IT support if your account remains locked.",
            "Never share your password or OTP with anyone."
        ]
    },

    "network_guide": {
        "title": "Network Troubleshooting Guide",
        "content": [
            "Issue: Wi-Fi connected but no internet access.",
            "1. Disconnect and reconnect to the Wi-Fi network.",
            "2. Check whether other devices have internet access.",
            "3. Restart your computer.",
            "4. Run ipconfig /flushdns in Command Prompt.",
            "5. Run the Windows network troubleshooter.",
            "6. Contact IT support if the issue persists."
        ]
    },

    "outlook_guide": {
        "title": "Microsoft Outlook Troubleshooting Guide",
        "content": [
            "Issue: Outlook is not sending or receiving emails.",
            "1. Verify your internet connection.",
            "2. Check whether Outlook is in offline mode.",
            "3. Restart the Outlook application.",
            "4. Check your mailbox storage capacity.",
            "5. Verify your email account settings.",
            "6. Contact IT support if the problem continues."
        ]
    },

    "windows_guide": {
        "title": "Windows Troubleshooting Guide",
        "content": [
            "Issue: Computer is running slowly.",
            "1. Restart your computer.",
            "2. Open Task Manager using Ctrl + Shift + Esc.",
            "3. Check CPU and memory usage.",
            "4. Close unnecessary applications.",
            "5. Check available disk storage.",
            "6. Check for approved Windows updates.",
            "7. Contact IT support if performance remains poor."
        ]
    }
}

styles = getSampleStyleSheet()

for filename, document in documents.items():

    path = f"knowledge_base/{filename}.pdf"

    pdf = SimpleDocTemplate(path)

    content = [
        Paragraph(document["title"], styles["Title"]),
        Spacer(1, 20)
    ]

    for line in document["content"]:
        content.append(Paragraph(line, styles["Normal"]))
        content.append(Spacer(1, 10))

    pdf.build(content)

    print(f"Created: {path}")

print("\nAll knowledge base documents created successfully!")
