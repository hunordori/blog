---
title: Building my dream dashboard in Zabbix
date: 2026-12-19
categories: [monitoring, work]
description: A journey to monitor resources
status:
  - done
tags:
  - work
  - AI
  - blog
  - Zabbix
image:
  path: assets/img/posts/2026/8/homelab/homelab_story_cover.webp
  alt: From an 8 port switch to 15U rack in my living room
---
A long time ago I had this dream. Arrive at the office, take a glance at the dashboard, and reliably tell if everything works. The hardest part, even with AI help, is to translate the values into colors. At the end of the day, a human needs to read it.

Sudden changes at work. Increased workload and responsibilities. Thanks to those circumstances I had to shift my perspective. Managing (almost) alone a company’s IT systems is pretty challenging. 100 people, 2 locations (+1 a data center), some remote employees and budgetary challenges.

My first thought was to concentrate on changes that support my work and help me stay afloat. One immediate idea was monitoring and observability. It's way easier to act than to react. Missing backups, expiring certificates, increased CPU usage, or lack of disk space were frequent problems from the past. I prioritized them based on previous tickets and intuition. 

# First attempt: an intern project

I have the vision. Where do I start?

Because this idea was bugging me a long time ago, I did a lot of research on my own. I compared different solutions, weighing cost, features, look, ease of use, and how they would work long term. With our budget and needs, Zabbix looked the best. Spoiler alert: It turned out even more versatile than I expected.*

With a previous intern, we started exploring the basic terms. I did the initial research. I installed it multiple times in my home lab, than at work and started adding different sources. I really liked that it works out of the box with pfSense and I can monitor exotic things, like MQTT messages from my fan sensors. Also, you can find pretty extensive documentation (including video tutorials) online.

But I never had the time or patience to research every tiny detail. I signed up for Zabbix Academy courses, but in the end, my Uptime Kuma was my monitoring solution. (Both in my homelab and at work.)
So when I had an opportunity I delegated some tasks. We started with a meeting, and I shared what I learned. Host groups are mandatory. I talked about the role of templates and how you add a host. Then I gave him tiny tasks to complete, like monitoring switches or displaying all the fans in one grid. Gradually we started to explore more and more interesting features.

We aggregated all fan statuses into one dashboard across all servers and added NUT servers to check UPS statuses across the building. Maybe one of the most complex tasks was marking important ports on certain network switches and alerting us when one goes down or changes speed. (Good for important devices, like printers connected to various switches.)

Sadly his internship was over before we completed the project. I had other more important things to do, and the project went on the back burner. I noticed when things went down, but that was too reactive to my taste. So one weekend I started a project using Claude.

# Delegating Tasks to AI

Fast forward to today. I had to finish this to make my life easier. Over the years I learned the importance of a good note-taking system (second brain). I might research something or start working on a project, but something else interrupts me. I work better without interruptions, but we have to adapt. In that case, I have to be able to use my previous work.

I collected all of my knowledge, the work we did, and information about the infrastructure into one big plan. Next I worked on guardrails, making sure not to give more access than necessary. I started with read-only API keys. Making sure that AI doesn't do accidental modifications.

Adding systems one by one was a good approach. Eventually all Proxmox servers, all TrueNAS and Synology storage, and every important VM were there, even my Proxmox Backup Servers. I grabbed the list of problems we had before and prioritized the systems based on the issues that caused the longest downtime. They were (not in any particular order) the following:
- high disk utilization
- expiring certificates
- missed backups
- VMs were down after a restart
- Network issues, including high jitter or latency

A similar approach to other projects. Start small, start somewhere. The initial research recommended a simple deployment for our small infrastructure. One central server (no high availability at first) and 2 proxies (1 per site) I learned that I need a working version. Even if it doesn't have every feature, I shouldn't try to ship the final version immediately. That is impossible.

# What I monitor now

At this point I think I added most of our devices and services to our Zabbix server. This was the point where AI helped me a lot, researching solutions and executing them, adding new entries to the system, and giving me best practices. As the inventory grew I had to go back and change certain things. I learned about macros, how to use them with SNMP, and how to keep passwords and sensitive data safe.

After I had enough data, I started using the system, thinking about how to categorize and aggregate different metrics. Zabbix templates give a good base, but do I need all 250 metrics from a Windows Server, or only the important ones from my list?

The first dashboards were about network, VPN connection, jitter, and latency graphs. A broken VPN tunnel stops half of the company. Seeing increased latency or router CPU usage can indicate a problem. (For example, someone watching NDI feeds on the corporate network.)

During the process I found some serious blind spots. One was missed backups on some critical systems. (I liked to do selective backups, but when I add new VMs, I might forget to add them to the job.) BTW Proxmox Backup Server on TrueNAS is a perfect combo form SMBs.

Having this visibility further inspired me to do things I never thought would be possible. It is amazing to see all storage devices (4 Synologys and 2 TrueNAS) in one page and monitor volumes just with colors.
# After a Few Months

I wouldn't call it long-term, but I gained experience. I moved even closer to my dream dashboard. Now I have a dedicated mini PC, running Linux and displaying a slideshow of the "Executive Dashboard". Nothing too detailed, just colored hexagons, but enough to notice problems.

The next logical step after the dashboards was to create alerts and clear out false-positive problems. A cool discovery. I can use Proxmox native tags to mark a VM as "production" and display them on a hexagon. I only need to manage tagging in one place. Clear visual indicator if one VMs is red. 

Another test of the system was when we switched VeloCloud SD-WAN devices to newer ones and I had to modify the values on the dashboards (created by AI). Understanding and maintaining the system without AI help is still key. I am fine with giving some limited control to an agent. I wanted to see all metrics, including uptime from VeloCloud (API), SonicWall (SNMP), UniFi UDM Pro (API), and vSRX (SNMP). Merging these sources on one dashboard takes time. 

Having a general inventory and map of our system helps me to understand them and gives a good starting point for AI-assisted troubleshooting when something is acting up. With a read-only API key, I could query details way faster than I ever did before. Figuring out questions, like network issues, would take me hours. Now in Zabbix I have granularity down to switch ports, with history.

One example is an NDI camera that created multicast traffic on the corp network, because multiple people were watching the stream. Years of work paid off because painfully naming all ports on the switch UI, mapping them to the wall ports allowed me to narrow down the problem to one area.

The real benefit started showing up when I added different channels to receive notifications based on severity. I used email for information, combined with Pushover for high-severity problems. I can add a lot more, but for now I have a good base. I will use the system as it is for a little while and see if I can notice problems or early signs.

This project reinforced the idea: start working on different projects, because they will eventually help each other. Auditing switch port and naming them on the UI helped with my day-to-day work and understanding metrics after they are added to Zabbix.

I found Zabbix a great tool. With the help of an AI agent I was able to fast forward to the point where I can use it with real life data. Now I have a tiny Linux machine in my office that uses an old monitor as a prototype of my dream dashboard. 

\* We used PRTG before, but I evaluated Checkmk, Uptime Kuma, the Grafana stack, Netdata, Nagios Core, Icinga, Sensu.
