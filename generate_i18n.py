import json
import re

translations = {
    "Home": {
        "id": "Beranda",
        "zh": "首页"
    },
    "About": {
        "id": "Tentang Kami",
        "zh": "关于我们"
    },
    "Services": {
        "id": "Layanan",
        "zh": "服务项目"
    },
    "Port Clearance": {
        "id": "Keagenan Kapal",
        "zh": "港口清关"
    },
    "Clearance": {
        "id": "Keagenan",
        "zh": "清关"
    },
    "Contact": {
        "id": "Hubungi Kami",
        "zh": "联系我们"
    },
    "Contact Us": {
        "id": "Hubungi Kami",
        "zh": "联系我们"
    },
    "Emergency": {
        "id": "Darurat",
        "zh": "紧急支援"
    },
    "Emergency Supply": {
        "id": "Pasokan Darurat",
        "zh": "紧急物资供应"
    },
    "Initiate Supply": {
        "id": "Mulai Pasokan",
        "zh": "启动供应"
    },
    "View Capabilities": {
        "id": "Lihat Kapasitas",
        "zh": "查看我们的能力"
    },
    "Submit RFQ": {
        "id": "Kirim Permintaan Kutipan",
        "zh": "提交报价请求"
    },
    "Initiate Rapid Response": {
        "id": "Mulai Respons Cepat",
        "zh": "启动快速响应"
    },
    "BAM CHANDLER": {
        "id": "BAM CHANDLER",
        "zh": "BAM CHANDLER (巴淡船代)"
    },
    "Logistics Command Node": {
        "id": "Pusat Komando Logistik",
        "zh": "物流指挥节点"
    },
    "Strategic": {
        "id": "Strategis",
        "zh": "战略"
    },
    "Maritime": {
        "id": "Maritim",
        "zh": "海事"
    },
    "Agility.": {
        "id": "Ketangkasan.",
        "zh": "敏捷性。"
    },
    "We execute critical port clearance and cross-border logistics to minimize vessel downtime. Operating from Batam, we ensure immediate turnaround for vessels navigating the Malacca Strait.": {
        "id": "Kami menangani keagenan kapal dan logistik lintas batas secara kritis untuk menekan waktu tunggu kapal. Beroperasi dari Batam, kami memastikan kelancaran armada di Selat Malaka.",
        "zh": "我们执行关键的港口清关和跨境物流，以最大限度地减少船舶停工时间。我们在巴淡岛运营，确保航行于马六甲海峡的船舶能够立即周转。"
    },
    "Core": {
        "id": "Inti",
        "zh": "核心"
    },
    "Execution.": {
        "id": "Eksekusi.",
        "zh": "执行。"
    },
    "Engineered for absolute efficiency. We manage the critical path so your vessel remains fully operational without administrative or supply chain friction.": {
        "id": "Dirancang untuk efisiensi absolut. Kami mengelola jalur kritis agar kapal Anda tetap beroperasi penuh tanpa hambatan birokrasi atau rantai pasokan.",
        "zh": "专为绝对效率而设计。我们管理关键路径，以便您的船舶在没有行政或供应链摩擦的情况下保持全面运营。"
    },
    "Port Clearance": {
        "id": "Keagenan Kapal",
        "zh": "港口清关"
    },
    "Rapid Customs, Immigration, and Quarantine (CIQ) clearance. Direct Harbor Master coordination for immediate anchorage and pilotage, eliminating bureaucratic friction.": {
        "id": "Proses Bea Cukai, Imigrasi, dan Karantina (CIQ) yang sangat cepat. Koordinasi langsung dengan Syahbandar untuk izin labuh dan pandu, memangkas birokrasi.",
        "zh": "快速的海关、移民和检疫 (CIQ) 清关。直接与港务长协调，实现立即锚泊和引航，消除官僚摩擦。"
    },
    "Spare Parts": {
        "id": "Suku Cadang",
        "zh": "备件"
    },
    "Sourcing critical OEM marine engine spares through Singapore/Malaysia. Cross-border logistics managing complex import customs for direct-to-vessel delivery.": {
        "id": "Pengadaan suku cadang mesin kelautan OEM dari Singapura/Malaysia. Mengelola logistik lintas batas dan bea cukai untuk pengiriman langsung ke kapal.",
        "zh": "通过新加坡/马来西亚采购关键的 OEM 船用发动机备件。跨境物流管理复杂的进口海关，实现直接送达船舶。"
    },
    "Engineering": {
        "id": "Rekayasa Teknik",
        "zh": "工程"
    },
    "High-tolerance local fabrication. CNC machining and metallurgical matching to manufacture obsolete structural components for rapid restoration.": {
        "id": "Fabrikasi lokal presisi tinggi. Pemesinan CNC dan pencocokan metalurgi untuk membuat komponen usang guna perbaikan kapal yang cepat.",
        "zh": "高公差本地制造。数控加工和冶金匹配，制造过时的结构部件，实现快速修复。"
    },
    "Geographic": {
        "id": "Geografis",
        "zh": "地理位置"
    },
    "Advantage.": {
        "id": "Keunggulan.",
        "zh": "优势。"
    },
    "Supported": {
        "id": "Dukungan untuk",
        "zh": "支持的"
    },
    "Vessel Classes.": {
        "id": "Kelas Kapal.",
        "zh": "船舶等级。"
    },
    "Bulk Carriers": {
        "id": "Kapal Curah (Bulk Carrier)",
        "zh": "散货船"
    },
    "VLCCs & Tankers": {
        "id": "Kapal Tangki & VLCC",
        "zh": "超大型油轮 (VLCC) & 油轮"
    },
    "Offshore Support Vessels": {
        "id": "Kapal Pendukung Lepas Pantai (OSV)",
        "zh": "海工支援船"
    },
    "Container Ships": {
        "id": "Kapal Kontainer",
        "zh": "集装箱船"
    },
    "Demurrage Hours": {
        "id": "Jam Demurrage",
        "zh": "滞期时间 (小时)"
    },
    "AOH Support": {
        "id": "Dukungan Di Luar Jam Kerja",
        "zh": "下班后 (AOH) 支持"
    },
    "Fastest CIQ Clearance": {
        "id": "Izin CIQ Tercepat",
        "zh": "最快 CIQ 清关"
    },
    "Tri-Country Logistics Hub": {
        "id": "Pusat Logistik Tiga Negara",
        "zh": "三国物流枢纽"
    },
    "About Us": {
        "id": "Tentang Kami",
        "zh": "关于我们"
    },
    "Company Profile": {
        "id": "Profil Perusahaan",
        "zh": "公司简介"
    },
    "Keeping Your": {
        "id": "Menjaga Armada Anda",
        "zh": "保障您的"
    },
    "Fleet Moving": {
        "id": "Tetap Berlayar",
        "zh": "船队前行"
    },
    "Forward.": {
        "id": "Ke Depan.",
        "zh": "不息。"
    },
    "As a specialized ship chandler operating at the crossroads of global maritime trade, we understand that in the shipping industry, time is your most valuable asset. We are dedicated to ensuring your vessels remain operational, compliant, and ready for their next voyage without unnecessary delays.": {
        "id": "Sebagai penyedia perbekalan kapal khusus di persimpangan perdagangan maritim global, kami paham bahwa waktu adalah aset berharga. Kami berdedikasi menjaga kapal Anda beroperasi penuh tanpa penundaan.",
        "zh": "作为在全球海上贸易十字路口运营的专业船舶供应商，我们深知在航运业中，时间是您最宝贵的资产。我们致力于确保您的船舶保持运转、合规并随时准备下一次航行，避免不必要的延误。"
    },
    "While we can provide a wide range of maritime supplies, our true expertise lies in keeping your engines running and your systems online. We are specialists in the rapid sourcing, supply, and custom fabrication of critical ship spare parts for vessels calling at Batam and Singapore.": {
        "id": "Keahlian utama kami adalah menjaga mesin dan sistem kapal Anda tetap berjalan. Kami spesialis dalam pengadaan cepat dan fabrikasi suku cadang kapal untuk kapal yang bersandar di Batam dan Singapura.",
        "zh": "虽然我们提供广泛的海事物资，但我们真正的专长在于让您的发动机保持运转，系统保持在线。我们专注于为停靠巴淡岛和新加坡的船舶快速采购、供应和定制关键的船舶备件。"
    },
    "Our Story: Built on Solving the": {
        "id": "Kisah Kami: Solusi untuk",
        "zh": "我们的故事：解决"
    },
    "Hardest Problems": {
        "id": "Masalah Tersulit",
        "zh": "最难的问题"
    },
    "Every hour a vessel spends immobilized waiting for a critical component is an hour of lost revenue. We founded BAM Chandler after seeing firsthand how often shipping operators struggled with vessel downtime simply because a specific spare part was obsolete, discontinued, or temporarily out of stock globally.": {
        "id": "Setiap jam kapal lumpuh menunggu suku cadang berarti kehilangan pendapatan. Kami mendirikan BAM Chandler karena melihat operator kapal kesulitan mengatasi 'downtime' akibat suku cadang usang atau kehabisan stok global.",
        "zh": "船舶因等待关键部件而停运的每一个小时都是收入的损失。我们亲眼目睹航运运营商经常因为特定备件过时、停产或全球暂时缺货而面临船舶停工的困境，因此成立了 BAM Chandler。"
    },
    "We realized that traditional sourcing wasn't always enough. We didn't just want to be another middleman searching the same empty catalogs; we wanted to provide guaranteed solutions.": {
        "id": "Kami sadar pencarian tradisional tidak selalu cukup. Kami tidak sekadar menjadi perantara yang mencari di katalog kosong; kami ingin memberikan solusi pasti.",
        "zh": "我们意识到传统的采购往往不够。我们不仅想成为在同样空空如也的目录中寻找的另一个中间商；我们希望提供有保障的解决方案。"
    },
    "That is why we established this business alongside a strategic, high-tech fabrication partner in Singapore. This partnership changed everything. Today, if a spare part is impossible to find in the market, we don’t just deliver bad news—we manufacture the solution. From reverse-engineering rare components to machining precise replacements, our founding mission is to ensure that a missing part never grounds your fleet.": {
        "id": "Itulah sebabnya kami bermitra dengan fasilitas fabrikasi teknologi tinggi di Singapura. Jika suku cadang hilang dari pasaran, kami tidak sekadar memberi kabar buruk—kami memproduksinya. Mulai dari rekayasa balik (reverse-engineering) hingga pemesinan presisi, misi kami adalah memastikan kapal Anda tidak terhambat hanya karena satu suku cadang.",
        "zh": "这就是为什么我们与新加坡的一家战略性高科技制造伙伴共同建立了这项业务。这次合作改变了一切。今天，如果在市场上找不到备件，我们不只是传达坏消息——我们制造解决方案。从对稀有部件进行逆向工程到精密加工替代品，我们的创立使命是确保缺失的部件永远不会让您的船队搁浅。"
    },
    "Strategic Geographic Advantage": {
        "id": "Keunggulan Geografis Strategis",
        "zh": "战略地理优势"
    },
    "Our operations are strategically anchored in Batam, utilizing the powerful maritime triangle of Batam, Singapore, and Malaysia. This positioning allows us to offer unmatched agility, cost-efficiency, and reach for vessels navigating the Malacca and Singapore Straits.": {
        "id": "Operasi kami berpusat di Batam, memanfaatkan segitiga maritim kuat Batam, Singapura, dan Malaysia. Hal ini memberikan ketangkasan dan efisiensi biaya tanpa tanding bagi kapal di Selat Malaka.",
        "zh": "我们的业务战略性地锚定在巴淡岛，利用巴淡岛、新加坡和马来西亚强大的海上三角区。这种定位使我们能够为航行在马六甲和新加坡海峡的船舶提供无与伦比的敏捷性、成本效益和覆盖范围。"
    },
    "Batam Hub": {
        "id": "Pusat Operasional Batam",
        "zh": "巴淡岛枢纽"
    },
    "Serving as our operational base, Batam is a booming center for global marine engineering. With major investments pouring into the region, it is aggressively expanding its shipyards, dry docks, and vessel repair facilities.": {
        "id": "Sebagai basis operasi kami, Batam adalah pusat rekayasa kelautan global yang berkembang pesat dengan berbagai galangan kapal dan fasilitas perbaikan yang modern.",
        "zh": "作为我们的运营基地，巴淡岛是蓬勃发展的全球海洋工程中心。随着大量投资涌入该地区，其造船厂、干船坞和船舶维修设施正在积极扩张。"
    },
    "Special economic status allows for highly efficient, cost-effective import/export of marine spare parts.": {
        "id": "Status Zona Perdagangan Bebas (FTZ) memungkinkan ekspor-impor suku cadang yang efisien dan hemat biaya.",
        "zh": "特殊的经济地位使得船用备件的进出口具有极高的效率和成本效益。"
    },
    "Just 20km from Singapore, it serves as the perfect logistical launchpad.": {
        "id": "Hanya 20km dari Singapura, ini merupakan landasan logistik yang sempurna.",
        "zh": "距离新加坡仅 20 公里，是完美的物流发射台。"
    },
    "Singapore Hub": {
        "id": "Pusat Logistik Singapura",
        "zh": "新加坡枢纽"
    },
    "As the undisputed maritime hub of Asia, Singapore provides us with rapid access to global freight routes, world-class marine networks, and most importantly, our advanced engineering and fabrication facilities. This ensures we can rapidly machine custom parts on demand.": {
        "id": "Sebagai hub maritim Asia, Singapura memberi kami akses langsung ke rute angkutan global dan fasilitas rekayasa canggih untuk fabrikasi suku cadang khusus.",
        "zh": "作为亚洲无可争议的海上枢纽，新加坡为我们提供了快速进入全球货运路线、世界级海事网络以及最重要的——我们先进的工程和制造设施的途径。这确保了我们可以按需快速加工定制零件。"
    },
    "The Malaysian Connection": {
        "id": "Konektivitas Malaysia",
        "zh": "马来西亚连接"
    },
    "We expand our sourcing network into Malaysia to complete our regional supply triad, easily tapping into the Malaysian industrial market to consolidate supplies.": {
        "id": "Kami memperluas jaringan ke Malaysia untuk memantapkan triade pasokan regional, memanfaatkan pasar industri untuk konsolidasi suku cadang.",
        "zh": "我们将采购网络扩展到马来西亚，以完善我们的区域供应三位一体，轻松利用马来西亚工业市场整合物资。"
    },
    "Our Core Focus:": {
        "id": "Fokus Utama Kami:",
        "zh": "我们的核心关注点："
    },
    "Parts & Fabrication": {
        "id": "Suku Cadang & Fabrikasi",
        "zh": "零部件与制造"
    },
    "Custom Fabrication": {
        "id": "Fabrikasi Khusus (Custom)",
        "zh": "定制加工"
    },
    "Engineered and machined in Singapore to exact specifications, allowing us to replace rare or obsolete ship components that are no longer available on the market.": {
        "id": "Direkayasa di Singapura dengan spesifikasi presisi, menggantikan komponen kapal langka yang tak lagi ada di pasaran.",
        "zh": "在新加坡按照精确规格进行工程设计和机加工，使我们能够替换市场上不再有售的罕见或过时的船舶部件。"
    },
    "Specialized Spare Parts": {
        "id": "Suku Cadang Khusus",
        "zh": "专业备件"
    },
    "OEM spare parts sourcing utilizing Singapore’s global maritime hub for rapid cross-border delivery.": {
        "id": "Pengadaan suku cadang OEM melalui Singapura untuk pengiriman lintas batas yang super cepat.",
        "zh": "利用新加坡全球海事枢纽采购 OEM 备件，实现快速跨境交付。"
    },
    "General Ship Spares": {
        "id": "Kebutuhan Kapal Umum",
        "zh": "通用船舶备件"
    },
    "Reliable, rapid delivery of routine maintenance components, engine parts, valves, pumps, and electrical systems.": {
        "id": "Pengiriman suku cadang pemeliharaan rutin, katup, pompa, dan sistem listrik yang handal dan cepat.",
        "zh": "可靠、快速地交付日常维护组件、发动机零件、阀门、泵和电气系统。"
    },
    "Operational Capabilities": {
        "id": "Kapasitas Operasional",
        "zh": "运营能力"
    },
    "Services Overview": {
        "id": "Gambaran Layanan",
        "zh": "服务概览"
    },
    "Bridging Batam, Singapore, and Malaysia to deliver absolute operational certainty for your fleet.": {
        "id": "Menghubungkan Batam, Singapura, dan Malaysia untuk memberi kepastian operasional mutlak bagi armada Anda.",
        "zh": "连接巴淡岛、新加坡和马来西亚，为您的船队提供绝对的运营确定性。"
    },
    "01 / CLEAR": {
        "id": "01 / KEAGENAN",
        "zh": "01 / 清关"
    },
    "02 / PROCURE": {
        "id": "02 / PENGADAAN",
        "zh": "02 / 采购"
    },
    "03 / FABRICATE": {
        "id": "03 / FABRIKASI",
        "zh": "03 / 制造"
    },
    "Rapid Port Clearance": {
        "id": "Izin Keagenan Kapal Cepat",
        "zh": "快速港口清关"
    },
    "Navigating local maritime regulations requires precision and deep regional authority relationships. We provide expedited port clearance services exclusively for vessels calling at Batam. Our dedicated agency team handles all CIQ (Customs, Immigration, Quarantine) documentation, Harbor Master coordination, pilotage, and anchorage arrangements. By streamlining the bureaucratic pipeline, we ensure your vessel achieves the fastest possible turnaround, entirely mitigating unnecessary demurrage and schedule disruptions.": {
        "id": "Regulasi maritim lokal butuh presisi dan koneksi otoritas yang kuat. Keagenan khusus kami menangani dokumen CIQ, koordinasi Syahbandar, dan labuh jangkar di Batam. Kami menekan birokrasi, memastikan perputaran tercepat, dan mencegah biaya demurrage.",
        "zh": "应对当地海事法规需要精确性和深厚的区域当局关系。我们专门为停靠巴淡岛的船舶提供加急的港口清关服务。我们专门的代理团队处理所有 CIQ 文件、港务长协调、引航和锚地安排。通过简化官僚流程，我们确保您的船舶实现最快的周转，完全避免不必要的滞期费和日程中断。"
    },
    "Precision Marine Components": {
        "id": "Komponen Laut Presisi",
        "zh": "精密船舶部件"
    },
    "Beyond standard off-the-shelf spares, we supply high-tolerance, marine-grade components engineered and sourced directly from advanced manufacturing hubs in Singapore. Whether you require specialized pump and valve overhauls, high-tensile steel structural components, or precision CNC-machined replacements for obsolete systems, our Singaporean engineering pipeline guarantees that your vessel receives components built to exact class specifications and uncompromising quality standards.": {
        "id": "Selain suku cadang umum, kami menyediakan komponen kelas laut toleransi tinggi yang direkayasa dari Singapura. Mulai dari katup khusus, baja tarik tinggi, hingga komponen CNC untuk sistem usang.",
        "zh": "除了标准的现成备件外，我们还提供高公差的船用级部件，这些部件是直接从新加坡的先进制造枢纽设计和采购的。无论您需要专门的泵和阀门大修、高抗拉强度钢结构部件，还是需要用于废弃系统的精密数控加工替代品，我们的新加坡工程管线都能保证您的船舶收到符合精确船级规范和不妥协质量标准的部件。"
    },
    "Logistics Integration": {
        "id": "Integrasi Logistik",
        "zh": "物流整合"
    },
    "When critical systems fail, wait times are not an option. We leverage Singapore’s status as the global maritime hub to source and secure OEM ship spare parts instantly. Our cross-border logistics network is purpose-built to move heavy marine engine spares, deck machinery, and vital electrical systems from Singapore directly to your vessel in Batam. We handle all complex import/export customs brokering, ensuring seamless, same-day or next-day last-mile delivery to your deck.": {
        "id": "Bila sistem vital gagal, menunggu bukanlah opsi. Jaringan logistik lintas batas kami memindahkan alat berat kelautan dari Singapura langsung ke geladak kapal Anda di Batam dalam hari yang sama atau keesokan harinya.",
        "zh": "当关键系统发生故障时，等待不是一个选择。我们利用新加坡作为全球海事枢纽的地位，立即寻找并确保获得 OEM 船舶备件。我们的跨境物流网络专门用于将重型船用发动机备件、甲板机械和关键的电气系统从新加坡直接运送到您在巴淡岛的船舶上。我们处理所有复杂的进出口海关经纪业务，确保无缝的、当天或次日的最后一英里甲板交付。"
    },
    "Frequently Asked Questions": {
        "id": "Pertanyaan yang Sering Diajukan",
        "zh": "常见问题"
    },
    "How fast can you clear a vessel in Batam?": {
        "id": "Seberapa cepat Anda bisa memberikan izin kapal (Clearance) di Batam?",
        "zh": "你们在巴淡岛清关一艘船需要多长时间？"
    },
    "Our dedicated CIQ liaison officers can coordinate immediate port clearance within 4 hours, ensuring zero anchorage delays for urgent supply drops.": {
        "id": "Petugas operasional CIQ kami mampu mengoordinasikan izin dalam 4 jam, tanpa penundaan berlabuh untuk pengisian darurat.",
        "zh": "我们专门的 CIQ 联络官可以在 4 小时内协调立即港口清关，确保紧急物资投放的锚泊零延误。"
    },
    "Do you handle custom brokering for Singapore spares?": {
        "id": "Apakah Anda menangani broker bea cukai untuk suku cadang dari Singapura?",
        "zh": "你们处理新加坡备件的海关经纪业务吗？"
    },
    "Yes. We manage the entire cross-border bureaucratic pipeline. Spare parts sourced in Singapore are cleared via our bonded channels straight to your vessel in Batam.": {
        "id": "Ya, kami mengurus seluruh birokrasi pabean lintas batas. Suku cadang masuk via jalur berikat kami langsung ke kapal di Batam.",
        "zh": "是的。我们管理整个跨境官僚管道。在新加坡采购的备件通过我们的保税渠道直接清关到您在巴淡岛的船舶上。"
    },
    "Can you fabricate obsolete parts?": {
        "id": "Apakah bisa fabrikasi suku cadang mesin yang sudah tidak diproduksi lagi (obsolete)?",
        "zh": "你们能制造过时的零件吗？"
    },
    "Absolutely. We partner with advanced high-tolerance CNC machining hubs in Singapore to reverse-engineer and manufacture components no longer available on the open market.": {
        "id": "Tentu. Kami bermitra dengan hub permesinan CNC toleransi tinggi di Singapura untuk rekayasa balik komponen yang sudah usang.",
        "zh": "绝对可以。我们与新加坡先进的高公差数控加工中心合作，对公开市场上不再供应的组件进行逆向工程和制造。"
    },
    "What are your support hours?": {
        "id": "Kapan jam operasional dukungan Anda?",
        "zh": "你们的支持时间是怎样的？"
    },
    "Maritime operations never sleep. We operate a 24/7 AOH (After Office Hours) logistics desk capable of initiating emergency supply protocols at any time of day.": {
        "id": "Operasi maritim tidak pernah tidur. Kami menjalankan meja logistik AOH 24/7 yang siap merespons pasokan darurat kapan saja.",
        "zh": "海事运营从不休眠。我们运营 24/7 的下班后 (AOH) 物流服务台，能够在一天的任何时间启动紧急供应协议。"
    },
    "Port Clearance &": {
        "id": "Keagenan Kapal &",
        "zh": "港口清关与"
    },
    "Agency Services": {
        "id": "Layanan Keagenan",
        "zh": "代理服务"
    },
    "We turn clearance from a financial liability into a competitive advantage.": {
        "id": "Kami mengubah urusan keagenan dari beban finansial menjadi keunggulan operasional.",
        "zh": "我们将清关从一种财务负担转变为竞争优势。"
    },
    "Expedited agency services and CIQ documentation exclusively for vessels calling at Batam.": {
        "id": "Layanan keagenan dan dokumen CIQ cepat khusus untuk kapal yang bersandar di Batam.",
        "zh": "专门为停靠巴淡岛的船舶提供加急代理服务和 CIQ 文件办理。"
    },
    "The Cost of Friction": {
        "id": "Biaya dari Hambatan",
        "zh": "摩擦的成本"
    },
    "Standard clearance in congested regional hubs can take 24-48 hours. For a modern VLCC or Container vessel, this translates to tens of thousands of dollars in daily demurrage and off-hire losses.": {
        "id": "Proses birokrasi di hub regional yang padat bisa memakan waktu 24-48 jam. Untuk kapal VLCC atau Kontainer, ini berarti kerugian ribuan dolar per hari.",
        "zh": "在拥堵的区域枢纽进行标准清关可能需要 24-48 小时。对于现代化的超大型油轮或集装箱船来说，这意味着每天数万美元的滞期费和停租损失。"
    },
    "Speed is a direct cost-saving measure. By routing clearance and supply operations through Batam, Fleet Managers bypass the severe congestion of the Singapore strait's primary anchorage areas.": {
        "id": "Kecepatan adalah penghematan biaya langsung. Melalui Batam, Manajer Armada menghindari kemacetan parah di area jangkar Singapura.",
        "zh": "速度是直接的成本节约措施。通过经由巴淡岛安排清关和供应作业，船队经理可以避开新加坡海峡主要锚泊区的严重拥堵。"
    },
    "Pre-Arrival Processing": {
        "id": "Proses Pra-Kedatangan",
        "zh": "到达前处理"
    },
    "Documentation submitted to Batam authorities 48 hours prior to vessel entering the sector.": {
        "id": "Dokumentasi diserahkan ke otoritas Batam 48 jam sebelum kapal masuk sektor.",
        "zh": "在船舶进入该扇区前 48 小时向巴淡岛当局提交文件。"
    },
    "Harbor Master Liaison": {
        "id": "Koordinasi Syahbandar",
        "zh": "港务长联络"
    },
    "Direct coordination with Batam port control to prevent drifting or unnecessary holding patterns.": {
        "id": "Koordinasi langsung dengan kontrol pelabuhan Batam untuk mencegah waktu tunggu tak perlu.",
        "zh": "直接与巴淡港口控制中心协调，以防止船舶漂流或不必要的盘旋。"
    },
    "CIQ Clearance.": {
        "id": "Izin CIQ.",
        "zh": "CIQ 清关。"
    },
    "Customs, Immigration, and Quarantine officers brought directly to ship-side via dedicated launch.": {
        "id": "Petugas Bea Cukai, Imigrasi, dan Karantina diantar langsung ke sisi kapal via armada khusus.",
        "zh": "海关、移民和检疫官员通过专门的交通艇直接带到船边。"
    },
    "Compliance & Safety": {
        "id": "Kepatuhan & Keamanan",
        "zh": "合规与安全"
    },
    "Executing rapid port clearance requires absolute adherence to maritime law. We operate in strict compliance with both Indonesian local regulations and international shipping standards (ISPS Code).": {
        "id": "Eksekusi cepat memerlukan kepatuhan absolut terhadap hukum maritim. Kami beroperasi mematuhi regulasi lokal Indonesia dan standar ISPS Code.",
        "zh": "执行快速的港口清关需要绝对遵守海事法律。我们的运营严格遵守印度尼西亚当地法规和国际航运标准（ISPS 规则）。"
    },
    "Our liaison teams maintain transparent, audited relationships with the Batam Harbor Master and Customs authorities. This rigorous compliance framework ensures your vessel is never detained for administrative errors or documentation failures, guaranteeing safe and lawful passage.": {
        "id": "Tim liaison kami menjaga hubungan yang transparan dengan Syahbandar dan Bea Cukai Batam. Kerangka kepatuhan yang kuat ini menjamin kelancaran kapal Anda.",
        "zh": "我们的联络团队与巴淡岛港务长和海关当局保持透明、受审计的关系。这种严格的合规框架确保您的船舶绝不会因行政错误或文件缺失而被扣留，从而保证安全合法的通行。"
    },
    "Request Technical Quote": {
        "id": "Minta Kutipan Teknis",
        "zh": "请求技术报价"
    },
    "Provide technical specs for fabrication, spares, or clearance operations.": {
        "id": "Berikan detail spesifikasi teknis untuk fabrikasi, suku cadang, atau keagenan.",
        "zh": "提供用于制造、备件或清关操作的技术规格。"
    },
    "Emergency Protocol": {
        "id": "Protokol Darurat",
        "zh": "紧急协议"
    },
    "Initiate Rapid Response": {
        "id": "Aktifkan Respons Cepat",
        "zh": "启动快速响应"
    },
    "Vessel Details": {
        "id": "Detail Kapal",
        "zh": "船舶详细信息"
    },
    "Requirements": {
        "id": "Kebutuhan",
        "zh": "要求"
    },
    "IMO Number / Vessel": {
        "id": "Nomor IMO / Nama Kapal",
        "zh": "IMO 编号 / 船名"
    },
    "Duty Officer Contact": {
        "id": "Kontak Petugas (Duty Officer)",
        "zh": "值班人员联系方式"
    },
    "The premium maritime logistics platform. Precision engineering, specialized spares, and rapid clearance for operations across Batam, Singapore, and Malaysia.": {
        "id": "Platform logistik maritim premium. Rekayasa presisi, suku cadang khusus, dan keagenan kapal cepat untuk Batam, Singapura, dan Malaysia.",
        "zh": "优质的海上物流平台。提供精密工程、专业备件以及横跨巴淡岛、新加坡和马来西亚的快速清关业务。"
    },
    "Navigation": {
        "id": "Navigasi",
        "zh": "导航"
    },
    "Operations Desk": {
        "id": "Meja Operasi",
        "zh": "运营台"
    },
    "All rights reserved.": {
        "id": "Hak Cipta Dilindungi.",
        "zh": "保留所有权利。"
    },
    "Frequently Asked": {
        "id": "Pertanyaan",
        "zh": "常见问题"
    },
    "Questions": {
        "id": "Yang Sering Diajukan",
        "zh": "解答"
    },
    "Addressing common fleet manager concerns.": {
        "id": "Menjawab kekhawatiran umum para manajer armada kapal.",
        "zh": "解决车队经理常见的担忧。"
    },
    "Company Profile": {
        "id": "Profil Perusahaan",
        "zh": "公司简介"
    },
    "BAM Chandler - Premium Maritime Logistics": {
        "id": "BAM Chandler - Logistik Maritim Premium",
        "zh": "BAM Chandler - 高端海事物流"
    },
    "By The Numbers": {
        "id": "Dalam Angka",
        "zh": "数据一览"
    }
}

# The JS Engine logic
js_content = """
// BAM Chandler i18n Translation Engine
const translations = """ + json.dumps(translations, indent=4) + """;

class Translator {
    constructor() {
        this.currentLang = localStorage.getItem('bam_lang') || 'en';
        this.init();
    }

    init() {
        // Build the language switcher
        this.injectSwitcher();
        
        // Cache original english text for all nodes
        this.cacheTextNodes();
        
        // Translate immediately if not english
        if(this.currentLang !== 'en') {
            this.translatePage(this.currentLang);
        }
        
        // Update active class on switcher
        this.updateSwitcherUI();
    }

    injectSwitcher() {
        const navbars = document.querySelectorAll('nav');
        if(!navbars || navbars.length === 0) return;
        
        // Only inject into the desktop navbar (the one with gap-8)
        let desktopNav = null;
        navbars.forEach(nav => {
            if(nav.classList.contains('hidden') && nav.classList.contains('md:flex')) {
                desktopNav = nav;
            }
        });
        
        if(!desktopNav) return;
        
        // Create language switcher wrapper
        const switcherHtml = `
            <div class="relative group ml-4">
                <button class="flex items-center gap-1 text-zinc-400 hover:text-white font-bold text-sm tracking-widest uppercase transition-colors">
                    <span class="material-symbols-outlined text-lg">language</span>
                    <span id="current-lang-label" class="mr-1">${this.currentLang.toUpperCase()}</span>
                    <span class="material-symbols-outlined text-sm">expand_more</span>
                </button>
                <div class="absolute right-0 top-full mt-2 w-32 glass-card rounded-lg border border-white/10 shadow-xl opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-300 flex flex-col overflow-hidden z-50">
                    <button class="lang-btn px-4 py-3 text-left text-sm font-bold text-white hover:bg-white/10 transition-colors uppercase" data-lang="en">EN - English</button>
                    <button class="lang-btn px-4 py-3 text-left text-sm font-bold text-white hover:bg-white/10 transition-colors uppercase border-t border-white/5" data-lang="id">ID - Bahasa</button>
                    <button class="lang-btn px-4 py-3 text-left text-sm font-bold text-white hover:bg-white/10 transition-colors uppercase border-t border-white/5" data-lang="zh">ZH - 中文</button>
                </div>
            </div>
        `;
        
        if(!document.getElementById('current-lang-label')) {
            desktopNav.insertAdjacentHTML('beforeend', switcherHtml);
            
            // Add listeners
            document.querySelectorAll('.lang-btn').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    e.preventDefault();
                    const newLang = e.currentTarget.getAttribute('data-lang');
                    this.setLanguage(newLang);
                });
            });
        }
    }

    updateSwitcherUI() {
        const label = document.getElementById('current-lang-label');
        if(label) label.textContent = this.currentLang.toUpperCase();
        
        document.querySelectorAll('.lang-btn').forEach(btn => {
            if(btn.getAttribute('data-lang') === this.currentLang) {
                btn.classList.add('text-ocean');
                btn.classList.remove('text-white');
            } else {
                btn.classList.add('text-white');
                btn.classList.remove('text-ocean');
            }
        });
    }

    setLanguage(lang) {
        if(this.currentLang === lang) return;
        this.currentLang = lang;
        localStorage.setItem('bam_lang', lang);
        
        this.updateSwitcherUI();
        this.translatePage(lang);
    }
    
    // Walk the DOM and cache original English text inside a data attribute
    cacheTextNodes() {
        const walkDOM = (node) => {
            // Skip script, style, and our switcher elements
            if (node.nodeName === 'SCRIPT' || node.nodeName === 'STYLE' || (node.classList && node.classList.contains('lang-btn'))) return;
            
            // It's a text node
            if (node.nodeType === 3) {
                const text = node.nodeValue.trim();
                // If it has text and we haven't cached it yet (prevent re-caching already translated text)
                if (text.length > 0 && !node.parentElement.hasAttribute('data-orig-text')) {
                    // Check if it matches a translation key
                    // To handle mixed inline tags (like <span class="text-ocean">Advantage</span>), we must be careful.
                    // Instead of full DOM replacement, we mark nodes that exactly match or contain our dictionary keys.
                    // Actually, a simpler way is to check the parent's innerHTML or innerText, but that breaks child spans.
                    
                    // Simple text node mapping
                    node.parentElement.setAttribute('data-orig-text-' + Array.prototype.indexOf.call(node.parentElement.childNodes, node), text);
                }
            } else {
                for (let i = 0; i < node.childNodes.length; i++) {
                    walkDOM(node.childNodes[i]);
                }
            }
            
            // Also cache placeholders
            if (node.nodeType === 1 && node.hasAttribute('placeholder')) {
                if(!node.hasAttribute('data-orig-placeholder')) {
                    node.setAttribute('data-orig-placeholder', node.getAttribute('placeholder'));
                }
            }
        };
        
        walkDOM(document.body);
    }

    translatePage(lang) {
        const walkDOMAndTranslate = (node) => {
            if (node.nodeName === 'SCRIPT' || node.nodeName === 'STYLE' || (node.classList && node.classList.contains('lang-btn'))) return;
            
            if (node.nodeType === 3) {
                const idx = Array.prototype.indexOf.call(node.parentElement.childNodes, node);
                const attrKey = 'data-orig-text-' + idx;
                
                if (node.parentElement.hasAttribute(attrKey)) {
                    const origText = node.parentElement.getAttribute(attrKey);
                    
                    // Do we have a translation?
                    if (lang === 'en') {
                        node.nodeValue = " " + origText + " "; // Restore original
                    } else if (translations[origText] && translations[origText][lang]) {
                        node.nodeValue = " " + translations[origText][lang] + " ";
                    }
                }
            } else {
                for (let i = 0; i < node.childNodes.length; i++) {
                    walkDOMAndTranslate(node.childNodes[i]);
                }
            }
            
            // Translate placeholders
            if (node.nodeType === 1 && node.hasAttribute('data-orig-placeholder')) {
                const origPlaceholder = node.getAttribute('data-orig-placeholder');
                if (lang === 'en') {
                    node.setAttribute('placeholder', origPlaceholder);
                } else if (translations[origPlaceholder] && translations[origPlaceholder][lang]) {
                    node.setAttribute('placeholder', translations[origPlaceholder][lang]);
                }
            }
        };
        
        walkDOMAndTranslate(document.body);
    }
}

document.addEventListener('DOMContentLoaded', () => {
    window.i18n = new Translator();
});
"""

# Now write this to js/i18n.js
import os
os.makedirs('js', exist_ok=True)
with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

# We also need to inject `<script src="js/i18n.js"></script>` into every HTML file right before </body>
files = ["index.html", "about.html", "services.html", "port-clearance.html", "contact.html"]
for file in files:
    if os.path.exists(file):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if '<script src="js/i18n.js"></script>' not in content:
            content = content.replace('</body>', '    <script src="js/i18n.js"></script>\n</body>')
            
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
        
print("Successfully generated translation engine and injected into HTML files.")
