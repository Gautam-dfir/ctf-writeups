# 🔴 Carnage — TryHackMe Writeup

---

## 📌 Introduction

In this challenge, we investigated a malicious packet capture using Wireshark.
The scenario involved a phishing email containing a malicious Word document. After enabling macros, the victim system started communicating with malicious infrastructure.

**Objective:** Analyze the PCAP file and identify:

- Malicious HTTP activity
- ZIP file downloads
- SSL certificate information
- Cobalt Strike infrastructure
- Post-infection traffic
- SMTP and DNS activity
- 
--- 

![INTRO](carnage.png)

---

## 🧩 Scenario

Eric Fischer from the Purchasing Department at Bartell Ltd received a malicious email attachment disguised as a Word document. After clicking **Enable Content**, suspicious outbound traffic was detected by the SOC team.

We were provided with a PCAP file and tasked with identifying the malicious activity.

---

## 🛠️ Tools Used

| Tool | Purpose |
|------|---------|
| Wireshark | Packet capture analysis |
| VirusTotal | Threat intelligence |


---

## 📡 Task 2 — Traffic Analysis

---
![](question1-4.png) 

--- 

### ❓ Q2.1 — What was the date and time for the first HTTP connection to the malicious IP?

**✅ Answer:** `2021-09-24 16:44:38`

**Steps:**

Configure timestamp format in Wireshark:
```
Edit → Preferences → Columns → Time → UTC Date and Time
```

Apply filter:
```wireshark
http
```

The first suspicious HTTP connection to the malicious IP contained the required timestamp.

---

![](time.png)

--- 


### ❓ Q2.2 — What is the name of the zip file that was downloaded?

**✅ Answer:** `documents.zip`

**Steps:**

Using the HTTP packet from Q2.1, inspect the request URI. Follow the HTTP stream:
```
Right Click → Follow → HTTP Stream
```

---
![](document.png)

---


### ❓ Q2.3 — What was the domain hosting the malicious zip file?

**✅ Answer:** `attirenepal.com`

**Steps:**

Expand the HTTP section and check the `Host` header:
```
Hypertext Transfer Protocol → Host
```

---

![](host.png)

--- 

### ❓ Q2.4 — Without downloading the file, what is the name of the file in the zip?

**✅ Answer:** `chart-1530076591.xlS`

**Steps:**

Follow the TCP stream:
```
Right Click → Follow → TCP Stream
```

Inside the raw ZIP data, the filename is stored in the archive header — no extraction needed.

---
![](file_in.png)

--- 

### ❓ Q2.5 — What is the name of the webserver of the malicious IP?

**✅ Answer:** `LiteSpeed`

**Steps:**

Review the HTTP response headers in the same stream. Look for the `Server` header.

---
![](document.png)
 
--- 

### ❓ Q2.6 — What is the version of the webserver?

**✅ Answer:** `1.6. PHP/7.2.34`

**Steps:**

The version string appears directly below the `Server` header in the HTTP response.

---
![](document.png)

--- 

### ❓ Q2.7 — What were the three domains involved in malicious file downloads?

**✅ Answer:**
```
finejewels.com.au
thietbiagt.com
new.americold.com
```

**Steps:**

Apply DNS filter and narrow to the hint timeframe `16:45:11 → 16:45:30`:
```wireshark
dns && (frame.time >= "2021-09-24 16:45:11" && frame.time <= "2021-09-24 16:45:30")
```

---
![](Screenshot_2026-05-14_20_35_21.png)
---


### ❓ Q2.8 — Which certificate authority issued the SSL cert to the first domain?

**✅ Answer:** `GoDaddy`

**Steps:**

Follow the TLS stream for the first suspicious domain. The issuer field in the SSL certificate reveals the CA.

---
![](Screenshot_2026-05-14_20_39_21.png)

---


### ❓ Q2.9 — What are the two IP addresses of the Cobalt Strike servers?

**✅ Answer:**
```
185.106.96.158
185.125.204.174
```

**Steps:**

Navigate to:
```
Statistics → Conversations → TCP (sort by packet count)
```

Check suspicious external IPs on VirusTotal → Community section confirms Cobalt Strike C2.

---
![](Screenshot_2026-05-14_20_40_22.png)
---
![](Screenshot_2026-05-14_20_40_34.png)
---
![](Screenshot_2026-05-14_20_41_24.png)
---




### ❓ Q2.10 — What is the Host header for the first Cobalt Strike IP?

**✅ Answer:** `ocsp.verisign.com`

**Steps:**

Filter by first C2 IP:
```wireshark
ip.addr == 185.106.96.158
```

Follow the HTTP stream and check the `Host` header.

---
![](Screenshot_2026-05-14_20_42_37.png) 
--- 


### ❓ Q2.11 — What is the domain name for the first Cobalt Strike IP?

**✅ Answer:** `survmeter.live`

**Steps:**

Filter DNS responses resolving to the first C2 IP:
```wireshark
dns.a == 185.106.96.158
```

Confirmed additionally via VirusTotal.

---
![](Screenshot_2026-05-14_20_43_28.png)
--- 

### ❓ Q2.12 — What is the domain name for the second Cobalt Strike IP?

**✅ Answer:** `securitybusinpuff.com`

**Steps:**

Filter DNS responses resolving to the second C2 IP:
```wireshark
dns.a == 185.125.204.174
```

---

### ❓ Q2.13 — What is the domain name of the post-infection traffic?

**✅ Answer:** `maldivehost.net`

**Steps:**

Filter POST requests:
```wireshark
http.request.method == "POST"
```

Follow the HTTP stream to identify the C2 domain used for post-infection communication.

---
![](Screenshot_2026-05-14_20_44_25.png)
--- 


### ❓ Q2.14 — What are the first eleven characters the victim sends to the malicious domain?

**✅ Answer:** `LIisQRWZI9`

**Steps:**

Filter traffic for the C2 host:
```wireshark
http.host == "maldivehost.net"
```

Follow the HTTP stream and extract the first 11 characters of the victim's outbound data.

---
![](Screenshot_2026-05-14_20_44_25.png)
--- 

### ❓ Q2.15 — What was the length of the first packet sent to the C2 server?

**✅ Answer:** `281`

**Steps:**

Review the POST request packet and check the packet length field in the packet details pane.

---
![](Screenshot_2026-05-14_20_45_48.png)
--- 


### ❓ Q2.16 — What was the Server header for the malicious domain?

**✅ Answer:** `Apache/2.4.49 (cPanel) OpenSSL/1.1.1l mod_bwlimited/1.4`

**Steps:**

Review the HTTP response headers in the same stream from Q2.15. Locate the `Server` field.

---
![alt text](Screenshot_2026-05-14_20_44_25.png)
--- 

### ❓ Q2.17 — When did the DNS query for the IP check domain occur?

**✅ Answer:** `[YOUR ANSWER HERE]`

**Steps:**

The malware queries an external API to get the victim's public IP. Filter:
```wireshark
ip.addr == 10.9.23.102 && dns && frame contains "api"
```

Note the timestamp from the filtered result.

---
![](Screenshot_2026-05-14_20_46_54.png)
---

### ❓ Q2.18 — What was the domain in the DNS query?

**✅ Answer:** `api.ipify.org`

**Steps:**

Follow the UDP stream from Q2.17. The domain queried is visible directly in the DNS request.

---
![](Screenshot_2026-05-14_20_47_02.png)
---

### ❓ Q2.19 — What was the first MAIL FROM address observed?

**✅ Answer:** `farshin@mailfa.com`

**Steps:**

Filter SMTP MAIL FROM requests:
```wireshark
smtp.req.parameter contains "MAIL"
```

---
![](Screenshot_2026-05-14_20_47_53.png)
---

### ❓ Q2.20 — How many packets were observed for SMTP traffic?

**✅ Answer:** `1439`

**Steps:**

Apply the SMTP filter and check the packet count in Wireshark's status bar.

---
![alt text](Screenshot_2026-05-14_20_48_17.png)
---


--- - 


![COMPLETE!](Screenshot_2026-05-14_20_09_12.png)


----


## 🏁 Conclusion

This challenge provided hands-on experience in:

- HTTP traffic analysis
- DNS investigation
- SMTP analysis
- SSL certificate inspection
- Threat intelligence enrichment using VirusTotal
- Detecting Cobalt Strike infrastructure
- Following TCP and HTTP streams in Wireshark

The room was an excellent exercise for understanding real-world malware traffic analysis and post-infection network behavior.
