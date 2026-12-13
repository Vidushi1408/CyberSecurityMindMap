# [label, detail]
TREE = [
 {"name":"Foundational Principles","key":"p","side":"L","groups":[
  ["CIA Triad",[
   ["Confidentiality: only authorised access","Keep data secret from those not entitled to it. Tools: encryption, access control, MFA."],
   ["Integrity: no unauthorised change","Data stays accurate and untampered. Tools: hashing, digital signatures, checksums."],
   ["Availability: there when needed","Systems and data stay usable. Tools: backups, redundancy, DDoS protection."],
   ["+ Authenticity and non-repudiation","Proof of who sent something, and that they cannot later deny it. Digital signatures provide both."]]],
  ["Design Principles",[
   ["Least privilege and need-to-know","Give each user or process only the access its task requires."],
   ["Defence in depth: layered controls","Several independent layers, so one failure does not expose everything."],
   ["Zero Trust: never trust, always verify","No user or device is trusted by default, inside or outside the network. Verification is continuous."],
   ["Separation of duties","No single person controls a whole critical task."]]],
  ["Access Control (IAM)",[
   ["AAA: authentication, authorisation, audit","Who are you, what may you do, and what did you do. The third A is often called accounting."],
   ["Models: DAC, MAC, RBAC","Discretionary (owner decides), Mandatory (system-wide labels and clearances), Role-Based (by job role)."],
   ["Multi-factor authentication","Two or more of: something you know, have, or are."]]],
  ["Cryptography",[
   ["Symmetric, one shared key: AES","Fast, good for bulk data. The hard part is sharing the key. DES is broken and 3DES is deprecated."],
   ["Asymmetric, key pair: RSA, ECC","Public key encrypts, private key decrypts. Used for key exchange (TLS) and digital signatures."],
   ["Hashing, one-way: SHA-256, SHA-3","Fixed-length digest for integrity. Store passwords with a slow, salted scheme such as bcrypt or Argon2."]]],
  ["Defence Mechanisms",[
   ["Firewalls: packet, stateful, proxy, NGFW","Filter traffic between trusted and untrusted networks by rules."],
   ["IDS detects, IPS blocks","IDS is passive and alerts. IPS sits in line and stops traffic. Both use signature or anomaly detection."],
   ["Endpoint, patching, backups, SIEM/SOC","Protect devices, close known flaws, recover from damage, and monitor centrally."]]],
  ["Governance, Risk, Compliance",[
   ["Risk: identify, assess, treat, monitor","Likelihood and impact decide priority. Treatment: mitigate, transfer, avoid or accept."],
   ["ISO/IEC 27001:2022, certifiable ISMS","Information Security Management System. Annex A has 93 controls in 4 themes: organisational, people, physical, technological."],
   ["NIST CSF 2.0: 6 functions","Govern, Identify, Protect, Detect, Respond, Recover. Version 2.0 (2024) added Govern."],
   ["CIS Controls v8.1: 18 controls","Prioritised safeguards grouped into three Implementation Groups."],
   ["Policies, training, incident response","Written rules, aware staff, and a rehearsed plan: prepare, detect, contain, eradicate, recover, learn."]]],
 ]},
 {"name":"Threat Landscape","key":"t","side":"L","groups":[
  ["Malware",[
   ["Virus, worm, Trojan, spyware","A virus needs a host file, a worm spreads by itself, a Trojan poses as legitimate software, spyware secretly monitors."],
   ["Ransomware and Ransomware-as-a-Service","Encrypts or steals data for payment. RaaS rents the tooling to less skilled criminals."],
   ["Mobile RATs and fake APKs","Remote-access Trojans sent as app files, often over messaging apps, to read OTPs and control the phone."]]],
  ["Social Engineering",[
   ["Phishing, spear phishing","Deceptive mail or sites. Spear phishing is personalised to one target."],
   ["Vishing, smishing, QR scams","Deception by phone call, SMS or QR code."],
   ["Pretexting, baiting, quid pro quo, tailgating","A false story, a tempting lure, a favour in exchange, or following someone through a secure door."]]],
  ["Network and Application",[
   ["DoS / DDoS","Flooding a service until real users cannot reach it."],
   ["Man-in-the-middle","Intercepting or altering traffic between two parties."],
   ["SQL injection, cross-site scripting","Untrusted input run as a database query or as script in another user's browser."],
   ["Zero-day exploits","Attacks on a flaw before a fix is available."],
   ["Password attacks: brute force, stuffing","Guessing passwords, or replaying ones leaked from other sites."]]],
  ["Cybercrimes on People",[
   ["Financial fraud: UPI, card, investment","Theft through payment systems, fake trading apps and crypto schemes."],
   ["'Digital arrest' extortion","Criminals pose as police or agencies on video calls. There is no such thing as digital arrest in Indian law."],
   ["Identity theft, SIM swap","Using someone's details or phone number to act as them."],
   ["Cyberbullying, stalking, morphing","Harassment, repeated unwanted contact, and fake or edited images."],
   ["Child grooming and abuse material","Predators build trust online to exploit minors."]]],
  ["Actors",[
   ["Criminals, organised gangs","Mainly motivated by money."],
   ["State-backed groups, hacktivists","Espionage and sabotage, or political causes."],
   ["Insiders: malicious or careless","People who already hold legitimate access."]]],
  ["Emerging Risks",[
   ["AI deepfakes and voice cloning","Convincing fake audio and video used for fraud and impersonation."],
   ["Supply-chain compromise","Attacking a supplier or software update to reach its customers."],
   ["IoT botnets, cloud misconfiguration","Weak devices hijacked in bulk; storage or access left open by mistake."],
   ["Quantum: harvest now, decrypt later","Data stolen today may be decrypted by future quantum computers, so post-quantum cryptography matters."]]],
 ]},
 {"name":"Cyber Laws in India","key":"l","side":"R","groups":[
  ["IT Act, 2000 (amended 2008)",[
   ["In force 17 Oct 2000; amendment 27 Oct 2009","India's main law on electronic records and cybercrime. Assented to on 9 June 2000."],
   ["ss. 4, 5: e-records, e-signatures valid","Legal recognition of electronic records and signatures."],
   ["s. 43: damage, unauthorised access (civil)","Compensation to the affected person for access, data theft, viruses and similar acts without permission."],
   ["s. 43A: firm's failure to protect data","Compensation for negligent handling of sensitive personal data. Due to be omitted when DPDP s. 44(2) commences (May 2027)."],
   ["s. 75: applies to acts outside India","Where the computer, system or network involved is in India."],
   ["s. 79: intermediary safe harbour","Platforms are not liable for user content if they follow due diligence and act on lawful orders."]]],
  ["IT Act Offences",[
   ["s. 65: source code tampering","Up to 3 years, or fine up to ₹2 lakh, or both."],
   ["s. 66: hacking (dishonest s. 43 acts)","Up to 3 years, or fine up to ₹5 lakh, or both."],
   ["66B stolen device, 66C identity theft","Up to 3 years; fine up to ₹1 lakh."],
   ["66D cheating by personation online","Up to 3 years and fine up to ₹1 lakh."],
   ["66E privacy violation (private images)","Up to 3 years, or fine up to ₹2 lakh, or both."],
   ["66F cyber terrorism: up to life","Attacks threatening India's unity, security or sovereignty."],
   ["67, 67A, 67B: obscene, explicit, child","67: first conviction up to 3 years and ₹5 lakh. 67A and 67B: first conviction up to 5 years and ₹10 lakh."],
   ["s. 66A struck down (Shreya Singhal, 2015)","The Supreme Court held it violated freedom of speech. No one can be charged under it."]]],
  ["IT Act Powers and Bodies",[
   ["69, 69A, 69B: intercept, block, monitor","Government powers over decryption, blocking public access, and traffic data monitoring."],
   ["70, 70A: critical infrastructure, NCIIPC","Protected systems; unauthorised access can bring up to 10 years."],
   ["70B: CERT-In, national incident agency","Failing to follow its directions: up to 1 year, or fine up to ₹1 crore, or both."],
   ["72, 72A: disclosure breaches (penalties)","Since 30 Nov 2023 these are money penalties: up to ₹5 lakh (s. 72) and ₹25 lakh (s. 72A)."],
   ["Adjudicating Officer; appeals to TDSAT","The Cyber Appellate Tribunal was merged into TDSAT in 2017."]]],
  ["Rules under the IT Act",[
   ["CERT-In 2022: report within 6 hours","Also keep ICT logs for 180 days in India and sync clocks to NIC/NPL time sources."],
   ["IT Rules 2021: intermediary due diligence","Grievance officer for all; extra duties for significant social media intermediaries, including first-originator tracing for messaging."],
   ["2026 amendment: label AI content","In force 20 Feb 2026. Covers synthetically generated information such as deepfakes."],
   ["2026: takedown cut from 36 to 3 hours","For court orders and reasoned government intimations."]]],
  ["DPDP Act 2023 + Rules 2025",[
   ["Consent, notice, purpose limits","Personal data may be processed with consent or for listed legitimate uses."],
   ["Rights: access, correct, erase, grievance","Data Principals may also nominate someone to act for them."],
   ["Under 18: verifiable parental consent","Tracking and targeted advertising aimed at children are restricted."],
   ["Breach: tell Board and affected people","Without delay, with a detailed report to the Board within 72 hours."],
   ["Penalty up to ₹250 crore","The highest slab is for failing to take reasonable security safeguards."],
   ["Phased: main duties from 13 May 2027","Rules notified 13 Nov 2025. Data Protection Board provisions started then; consent manager provisions after 12 months; most duties after 18 months."]]],
  ["Criminal Codes (from 1 July 2024)",[
   ["BNS 2023 replaced the IPC","Bharatiya Nyaya Sanhita. Older IPC section numbers no longer apply to new offences."],
   ["BNS 78 stalking, 318/319 cheating","Stalking covers monitoring a woman's internet or email use. s. 319 is cheating by personation."],
   ["BNS 111: organised crime incl. cyber","Organised crime expressly includes cyber-crimes."],
   ["BSA s. 63: electronic evidence","Bharatiya Sakshya Adhiniyam; certificate requirement that replaced s. 65B of the Evidence Act."],
   ["BNSS: zero FIR and e-FIR","A complaint can be filed regardless of jurisdiction, and information may be given electronically."]]],
  ["Other Laws and Regulators",[
   ["POCSO 2012: online abuse of children","Covers sexual harassment by electronic means and use of children in pornography."],
   ["Telecom Act 2023, cyber security rules","Telecom Cyber Security Rules 2024, amended 2025: security incidents and mobile number misuse."],
   ["RBI, SEBI (CSCRF), IRDAI directions","Sector rules for banks, securities market entities and insurers."],
   ["Puttaswamy (2017): privacy is a right","Supreme Court recognised privacy as a fundamental right."]]],
  ["Report a Cybercrime",[
   ["Call 1930: financial fraud, act fast","Quick reporting improves the chance of freezing the money."],
   ["cybercrime.gov.in","National Cyber Crime Reporting Portal, under I4C (Ministry of Home Affairs)."],
   ["Police / cyber cell FIR; CERT-In","Preserve screenshots, transaction IDs, emails and timestamps."]]],
 ]},
]
COLORS = {"p":"#0f766e","t":"#b42318","l":"#3730a3"}
AS_OF = "December 2026"

TREE.append({"name":"Ethics and Case Studies","key":"e","side":"R","groups":[
 ["Ethics of AI",[
  ["Bias and fairness","Models learn historical biases, which can skew hiring, lending, healthcare and policing."],
  ["Black box: explainability and accountability","If a decision cannot be explained, it is hard to challenge it or say who is responsible."],
  ["Surveillance and privacy","Facial recognition and profiling can erode individual freedoms."],
  ["Human control of critical decisions","Over-reliance in medicine, vehicles or weapons risks losing meaningful oversight."],
  ["Misuse, consent and data ownership","Deepfakes and fraud on one side; training data gathered without informed consent on the other."]]],
 ["Ethics of IoT",[
  ["Constant data collection","Devices record location, health and habits, often without users realising."],
  ["Weak device security","Who is responsible when a poorly secured device leaks data: the maker, the seller or the user?"],
  ["Informed consent","Long privacy policies and silent collection undermine real choice."],
  ["Physical safety","A failure or attack on medical devices, cars or industrial control can injure people."],
  ["The 'digital panopticon'","Smart homes, offices and cities can normalise constant monitoring."]]],
 ["Ethics of Blockchain",[
  ["Transparency vs privacy","A public, permanent ledger can expose users; strong anonymity can hide crime."],
  ["Ransom and laundering payments","Cryptocurrency is used in darknet markets, ransomware and fraud."],
  ["Energy cost of Proof-of-Work","Mining consumes large amounts of electricity."],
  ["Who is accountable?","Decentralisation leaves no clear party to regulate or blame."],
  ["ICO and NFT scams","Speculative markets with weak consumer protection."]]],
 ["Darknet Investigations",[
  ["Privacy vs security","Tor and encryption also protect journalists, activists and whistleblowers."],
  ["Mass surveillance and overreach","Wide data collection can sweep up innocent people."],
  ["Entrapment and deception","Undercover buying or selling can blur detecting a crime and provoking it."],
  ["Due process across borders","Evidence, surveillance and privacy laws differ between countries."]]],
 ["Cases from Course Notes",[
  ["Lucknow 'digital arrest': about ₹95 lakh","Fraudsters posing as officials, using fear and fake video calls, extorted the money. Press accounts differ on details."],
  ["Delhi card fraud: ₹2.6 crore, 18 held","Callers posed as bank staff to take OTPs and CVVs from SBI cardholders, using data leaked by call-centre insiders."],
  ["Gujarat crackdown: fake apps, deepfakes","Impersonation-based, multi-state frauds leading to arrests and recoveries. Taken from the course notes; not independently verified."],
  ["Sony PlayStation Network, 2011","An intrusion into Sony's network exposed data from about 77 million accounts. It was not a social engineering attack on users, whatever some notes say."]]],
 ["Landmark Incidents",[
  ["Suhas Katti, Chennai, 2004","Widely cited as India's first conviction under s. 67 of the IT Act, for obscene messages posted about a woman online."],
  ["Cosmos Bank, Pune, 2018: ₹94 crore","Malware let attackers bypass the ATM switch and approve fraudulent withdrawals in many countries."],
  ["AIIMS Delhi ransomware, 2022","Hospital servers were encrypted and services ran manually. A lesson in backups and network segmentation."]]],
]})
COLORS = {"p":("#2ee6c9","#0b7a6b"),"t":("#ff6b7a","#c01f3c"),"l":("#a394ff","#4b37c4"),"e":("#ffc15a","#a35c00")}

# 24x24 stroke icons, one per group
ICONS = {
 "CIA Triad":"M12 3L22 20H2Z M12 10v4 M12 17h.01",
 "Design Principles":"M12 2l9 5-9 5-9-5z M3 12l9 5 9-5 M3 17l9 5 9-5",
 "Access Control (IAM)":"M8 11a4 4 0 1 0 0-.1 M12 11h10 M18 11v4 M22 11v3",
 "Cryptography":"M5 11h14v10H5z M8 11V7a4 4 0 0 1 8 0v4 M12 15v2",
 "Defence Mechanisms":"M3 4h18v16H3z M3 9.3h18 M3 14.6h18 M9 4v5.3 M15 9.3v5.3 M9 14.6V20",
 "Governance, Risk, Compliance":"M5 4h14v17H5z M9 2h6v4H9z M8 13l3 3 5-6",
 "Malware":"M8 9a4 4 0 0 1 8 0v6a4 4 0 0 1-8 0z M8 12H3 M16 12h5 M8 16l-4 3 M16 16l4 3 M8 9L4 6 M16 9l4-3 M12 11v8",
 "Social Engineering":"M12 3v11a4 4 0 0 1-8 0l3 2 M12 3a2 2 0 1 0 .1 0",
 "Network and Application":"M12 12a10 10 0 1 0 .1 0 M2 22 M12 2v0",
 "Cybercrimes on People":"M12 4a4 4 0 1 0 .1 0 M4 21c0-5 4-8 8-8s8 3 8 8",
 "Actors":"M3 9c3-2 15-2 18 0-1 7-5 8-7 4h-4c-2 4-6 3-7-4z M7 12h2 M15 12h2",
 "Emerging Risks":"M13 2L4 14h7l-1 8 10-13h-7z",
 "IT Act, 2000 (amended 2008)":"M12 3v18 M6 21h12 M4 7h16 M4 7l-2.5 7h5z M20 7l-2.5 7h5z",
 "IT Act Offences":"M12 3L22 20H2Z M12 9v5 M12 17h.01",
 "IT Act Powers and Bodies":"M3 21h18 M4 10h16 M12 3l9 5H3z M6 10v11 M10 10v11 M14 10v11 M18 10v11",
 "Rules under the IT Act":"M6 3h9l4 4v14H6z M15 3v4h4 M9 12h7 M9 16h7",
 "DPDP Act 2023 + Rules 2025":"M12 2l8 3v7c0 5-4 8-8 10-4-2-8-5-8-10V5z M9 12l2 2 4-4",
 "Criminal Codes (from 1 July 2024)":"M14 4l6 6 M11 7l6 6 M15.5 8.5L4 20 M3 22h9",
 "Other Laws and Regulators":"M5 3h14v18H5z M9 3v18 M12 8h4 M12 12h4",
 "Report a Cybercrime":"M5 3h4l2 5-3 2c1 3 3 5 6 6l2-3 5 2v4c0 1-1 2-2 2C10 21 3 14 3 5c0-1 1-2 2-2z",
 "Ethics of AI":"M7 7h10v10H7z M10 10h4v4h-4z M9 3v4 M15 3v4 M9 17v4 M15 17v4 M3 9h4 M3 15h4 M17 9h4 M17 15h4",
 "Ethics of IoT":"M2 9c6-6 14-6 20 0 M5 13c4-4 10-4 14 0 M8.5 16.5c2-2 5-2 7 0 M12 20h.01",
 "Ethics of Blockchain":"M3 8h6v6H3z M15 8h6v6h-6z M9 11h6 M9 17h6v5H9z M6 14v5h3 M18 14v5h-3",
 "Darknet Investigations":"M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z M12 9a3 3 0 1 0 .1 0",
 "Cases from Course Notes":"M3 6h6l2 3h10v11H3z M8 14h8",
 "Landmark Incidents":"M5 22V3 M5 4h13l-3 4 3 4H5",
}
ICONS["Network and Application"]="M12 2a10 10 0 1 0 .1 0 M2 12h20 M12 2c6 6 6 14 0 20 M12 2c-6 6-6 14 0 20"
