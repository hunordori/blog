---
title: Building my dream dashboard in Zabbix
date: 2026-12-29
categories: [monitoring, work]
description: A journey to monitor all of the important resources
status:
  - done
tags:
  - work
  - AI
  - blog
  - Zabbix
image:
  path: assets/img/posts/2026/12/zabbix/zabbix_dashboard_main.webp
  alt: Close-up of a Zabbix dashboard showing the VPN link between two offices
---
I had long dreamed of arriving at the office, glancing at a single dashboard, and knowing with confidence that all our critical systems were working. Even with AI's help, the hardest part of realizing this dream is translating raw metrics into meaningful visual indicators that accurately reflect system health, since metrics ultimately require human judgement.

A sudden increase in my workload and responsibilities forced me to rethink my priorities and see that this dream had become an operational necessity. I was now managing our IT systems almost single-handedly for 100 people across two offices, a data center, and several remote workers, all on a tight budget.

To stay afloat, I first focused on changes that would directly support my daily work. Monitoring was an obvious priority, since preventing a problem is much easier than recovering from one. Missing backups, expiring certificates, high CPU usage, and low disk space had all caused recurring trouble, so I ranked them using the frequency of related past tickets and my own judgment.

# First attempt: An intern project

I had the vision. Where should I start?

Because this idea had been on my mind for a long time, I had already done quite a bit of independent research. I compared several solutions*, evaluating their cost, features, user interface, ease of use, and long-term suitability. Given our budget and requirements, [Zabbix](https://zabbix.com) seemed like the best option. Spoiler alert: It turned out to be even more versatile than I expected.

Working with a previous intern, I began exploring the platform and its basic concepts. I conducted the initial research, installed Zabbix several times in my [homelab](<{% post_url 2025-11-02-My Homelab Setup %}>), and eventually set it up at work. From there, I started integrating different datasources. I particularly liked its out-of-the-box compatibility with pfSense and its ability to monitor less conventional datasources, such as MQTT messages from my fan sensors. I also appreciated the extensive online documentation, including video tutorials.

However, I never had the time or patience to investigate every detail of the platform. I enrolled in Zabbix Academy courses, but ultimately continued using [Uptime Kuma](https://uptimekuma.co/) as my primary monitoring solution, both at home and at work.

When an opportunity arose to delegate some of the Zabbix work, I took it. I started by orienting my intern in a meeting where I introduced the foundational concepts of Zabbix, including host groups, templates, and the process of adding hosts. I then assigned small, manageable tasks, such as monitoring network switches or creating a dashboard that displayed fan statuses across multiple servers. Gradually, we began exploring more advanced features.

We eventually consolidated fan statuses from all our servers into a single dashboard and integrated NUT servers to monitor UPS status throughout the building. One of the more complex tasks involved identifying critical ports on specific network switches and configuring alerts to notify us whenever a port went down or its connection speed changed. This was particularly useful for monitoring important devices, such as printers connected to different switches.

Unfortunately, the internship ended before we could complete the project. I had other priorities, and the work gradually fell to the back burner. Although I would notice when something went down, this reactive approach was far from ideal. I wanted to know about problems before they affected operations, not discover them after the fact.

So, one weekend, I decided to revisit the project with the help of Claude.

# Delegating Tasks to AI

Fast-forward to today. I realized I needed to finish this project to make my own work easier. Over the years, I've learned the importance of maintaining a reliable note-taking system, or what some people call a "second brain." I might spend time researching a topic or making progress on a project, only to have something else interrupt me. I work best with uninterrupted time, but that's not always possible. When I have to step away from a project, I need a way to pick up where I left off without losing the knowledge and progress I've already accumulated.

To address this, I consolidated everything I had learned, the work we had completed, and the relevant infrastructure documentation into a single project plan. Next, I established some guardrails to ensure the AI had only the access it needed. I started with read-only API keys to prevent accidental changes to our systems.

Adding systems incrementally proved to be an effective approach. Eventually, I had integrated all our Proxmox servers, TrueNAS and Synology storage systems, critical virtual machines, and even our Proxmox Backup Servers.

I also reviewed our history of infrastructure problems and prioritized monitoring based on the issues that had caused the longest periods of downtime. These included, in no particular order:
- High disk utilization
- Expiring certificates
- Missed backups
- Virtual machines failing to restart properly after a reboot
- Network issues, including excessive jitter and latency

As with other projects, the key was to start small and make incremental progress. My initial research suggested that a relatively simple deployment would be sufficient for our small infrastructure: one central Zabbix server and two Zabbix proxies, with one proxy at each site. Each proxy would collect monitoring data from the systems at its respective site and forward that information to the central server.

I learned that getting a working version up and running was more important than trying to implement every feature from the beginning. The goal wasn't to deliver a perfect, fully featured solution immediately, but to build something functional that I could improve over time. Trying to deliver the final version right away would have been unrealistic.

# What I Monitor Now

At this point, I had added most of our devices and services to the Zabbix server. This was where AI became particularly useful. It helped me research solutions, implement them, add new entries to the monitoring system, and identify best practices. As the inventory grew, I also had to revisit some of my earlier configurations. I learned how to use macros, apply them to SNMP configurations, and handle passwords and other sensitive information securely.

Once I had collected enough data, I shifted my focus to making that information useful. I started thinking about how to categorize and consolidate different metrics. Zabbix templates provide a good starting point, but I had to consider whether I really needed all 250 metrics available for a Windows Server or whether a smaller selection of the most relevant indicators would be more useful.

My first dashboards focused on network health, VPN connectivity, jitter, and latency. A failed VPN tunnel can bring operations to a standstill for a significant portion of the company. Similarly, increasing latency or unusually high router CPU utilization can signal an emerging problem. For example, someone streaming NDI feeds across the corporate network could consume enough resources to affect network performance.

As I worked through the monitoring configurations, I also uncovered some significant blind spots. One involved missed backups on critical systems. I preferred selective backups, but whenever I added new virtual machines, I risked forgetting to include them in the appropriate backup jobs. This made it clear that monitoring backup status was just as important as monitoring system availability.

On a related note, Proxmox Backup Server and TrueNAS make an excellent combination for small and medium-sized businesses (SMBs).

Having this level of visibility also inspired me to explore possibilities I hadn't previously considered. It's particularly satisfying to see all our storage devices, four Synology systems and two TrueNAS systems, on a single dashboard and monitor both disk utilization and volume status through simple, color-coded indicators.

![Zabbix network dashboard with green tiles for VPN status, latency and jitter](assets/img/posts/2026/12/zabbix/network%20monitoring%20dashboard.webp)
![Zabbix dashboard with hexagons for VMs and backups, one row of backups in red](assets/img/posts/2026/12/zabbix/storage%20monitoring%20dashboard.webp)
![Zabbix bandwidth dashboard with monthly traffic gauges](assets/img/posts/2026/12/zabbix/bandwith%20monitoring%20dashboard.webp)
![Monitor in my office showing the storage dashboard](assets/img/posts/2026/12/zabbix/zabbix%20dashboard%20for%20storage%20monitoring.webp)
_Network, storage and bandwidth dashboards_
{: .photo-grid .cols-2 }

# After a Few Months

I wouldn't call this a long term implementation yet, but I've gained valuable experience and moved another step closer to my original vision. I now have a dedicated mini PC running Linux and displaying a slideshow of what I call the "Executive Dashboard." It doesn't show anything too detailed, just colored hexagons representing system health. That's enough to catch my attention when something goes wrong.

The next logical step was to configure alerts through email and push notifications and reduce false positives. This required fine tuning the default monitoring thresholds and settings to better reflect the characteristics of our infrastructure. Some default configurations did not accurately represent what was normal for our environment, so I had to adjust them to avoid unnecessary alerts.

![Zabbix dashboard with hexagons for every VM and backup, a few of them red or amber](assets/img/posts/2026/12/zabbix/zabbix%20dashboard%20with%20errors.webp)
_Dashboard with various errors_

One particularly useful discovery was that I could use native Proxmox tags to identify virtual machines as "production." The Proxmox integration in Zabbix allows me to filter VMs based on these tags and display only those labeled as production on the dashboard. Each matching VM appears as a hexagon, with its color indicating its current status. This means I only need to manage the tags in Proxmox rather than maintain separate classifications in multiple systems. If a production VM turns red, I have an immediate visual indication that something needs attention.

Another test of the system came when we replaced our VeloCloud SD WAN devices with newer models. I had to update some of the dashboard configurations that AI had helped create. This reinforced an important lesson: understanding and maintaining the system independently of AI assistance is essential. I'm comfortable giving an AI agent limited control, but I still need to understand the underlying configurations and how everything works.

I wanted to bring together metrics from several different sources, including uptime data from VeloCloud (API), SonicWall (SNMP), UniFi UDM Pro (API), and vSRX (SNMP). Consolidating these different data sources into a single dashboard takes time, particularly when each platform exposes information differently.

Having a centralized inventory and map of our infrastructure also gives me a better understanding of how everything fits together. It provides a useful starting point for AI assisted troubleshooting when something goes wrong. With read only API credentials, I can retrieve system details much faster than before. Investigating network problems that once took hours can now be approached more systematically. Zabbix gives me visibility down to individual switch ports, along with historical data that helps identify patterns and trace problems.

One example involved an NDI camera generating multicast traffic on the corporate network because multiple people were watching its stream. Years of infrastructure documentation and maintenance finally paid off. I had previously spent considerable time naming switch ports in the management interface and mapping them to physical wall ports. That work allowed me to narrow down the source of the problem to a specific area.

The real benefits became apparent when I configured notification channels based on the severity of an issue. I use email for informational notifications and Pushover for high severity alerts that require attention. There is much more I could configure, but I now have a solid foundation. My next step is to let the system run for a while and see whether it helps me identify problems and recognize early warning signs before they affect operations.

This project reinforced an important lesson: working on different projects can create benefits that extend beyond their original purpose. Auditing switch ports and documenting their locations in the management interface improved my day to day work and gave me a better understanding of the network metrics I eventually incorporated into Zabbix.

I've found Zabbix to be an excellent monitoring platform. With the help of an AI agent, I was able to accelerate development and reach the point where I could work with real infrastructure data much sooner than I might have otherwise. I now have a small Linux machine in my office, connected to an old monitor and displaying a working prototype of the dashboard I had envisioned.

*We previously used PRTG. I also evaluated Checkmk, Uptime Kuma, the Grafana stack, Netdata, Nagios Core, Icinga, and Sensu before settling on Zabbix.
