# Dynasties 文献核查清单（LITERATURE_CHECK）

论文：「Dynasties and turnover: eleven years of medal tables in software verification competitions」
核查日期：2026-12-18（核查时点）
核查方式：web 搜索 + 出版社/机构页面文本核对。本文件只收录实际核查过的条目；DOI 与页码均来自核查来源，未核查到的不填、不推测。无 DOI 的条目标注 arXiv 或出版社/书目页。

## 核查结论摘要

- 核真总数：**52 篇**（目标 ≥45，达成）。
- 分类计数：第 1 类 SV-COMP 历年报告 10 篇；第 2 类 BenchExec 与可靠基准方法学 8 篇；第 3 类主要获奖工具代表论文 19 篇；第 4 类竞赛与生态实证研究 9 篇；第 5 类方法学经典 6 篇。
- **重要更正（SV-COMP 2018）**：任务假设 2015–2025 共 11 篇 TACAS 报告。实际核查表明 **SV-COMP 2018 没有独立的 TACAS 报告论文**，只有竞赛网站结果页。证据三条：(a) SV-COMP 2024 报告（Springer 全文）的参考文献表在历年报告序列中由 2017 直接跳到 2019，无 2018 条目；(b) TACAS 2018（LNCS 10806）目录中「7th Competition on Software Verification」一节只收各工具的 competition contribution，无报告章；(c) SoSy-Lab 2018 年发表列表中无 SV-COMP 2018 报告。故第 1 类核真为 10 篇（2015–2017、2019–2025）。2018 年结果的官方出处为竞赛网站：https://sv-comp.sosy-lab.org/2018/results/results-verified/ （网站，非论文；正文引用 2018 年奖牌数据时应引该网站并注明无报告论文）。
- 标注说明：「核查来源 URL」为本次核查实际打开或搜索返回的页面；标注「经 SV-COMP 2024 报告参考文献表核查」的条目，其著录信息取自 Springer 上 SV-COMP 2024 报告全文的参考文献表（该页为出版社页，条目含 DOI 与页码），建议投稿前再逐条点开 DOI 复核一次。

## 第 1 类：SV-COMP 历年竞赛报告（10 篇）

| # | 作者 | 题名 | 会议/刊名 | 年份 | 卷期页码 | DOI / arXiv | 核查来源 URL |
|---|---|---|---|---|---|---|---|
| 1.1 | Dirk Beyer | Software Verification and Verifiable Witnesses (Report on SV-COMP 2015) | TACAS 2015, LNCS | 2015 | LNCS 9035, pp. 401–416 | 10.1007/978-3-662-46681-0_31 | https://link.springer.com/chapter/10.1007/978-3-662-46681-0_31 |
| 1.2 | Dirk Beyer | Reliable and Reproducible Competition Results with BenchExec and Witnesses (Report on SV-COMP 2016) | TACAS 2016, LNCS | 2016 | LNCS 9636, pp. 887–904 | 10.1007/978-3-662-49674-9_55 | https://www.sosy-lab.org/research/bib/Year/2016.html |
| 1.3 | Dirk Beyer | Software Verification with Validation of Results (Report on SV-COMP 2017) | TACAS 2017, LNCS | 2017 | LNCS 10206, pp. 331–349 | 10.1007/978-3-662-54580-5_20 | https://www.sosy-lab.org/research/bib/Year/2017.html |
| 1.4 | Dirk Beyer | Automatic Verification of C and Java Programs: SV-COMP 2019 | TACAS 2019 Part III, LNCS | 2019 | LNCS 11429, pp. 133–155 | 10.1007/978-3-030-17502-3_9 | https://link.springer.com/chapter/10.1007/978-3-030-17502-3_9 |
| 1.5 | Dirk Beyer | Advances in Automatic Software Verification: SV-COMP 2020 | TACAS 2020 Part II, LNCS | 2020 | LNCS 12079, pp. 347–367 | 10.1007/978-3-030-45237-7_21 | https://www.sosy-lab.org/research/bib/Keyword/COMPETITION-ON-SOFTWARE-VERIFICATION-SV-COMP-REPORT.html |
| 1.6 | Dirk Beyer | Software Verification: 10th Comparative Evaluation (SV-COMP 2021) | TACAS 2021 Part II, LNCS | 2021 | LNCS 12652, pp. 401–422 | 10.1007/978-3-030-72013-1_24 | https://link.springer.com/chapter/10.1007/978-3-030-72013-1_24 |
| 1.7 | Dirk Beyer | Progress on Software Verification: SV-COMP 2022 | TACAS 2022, LNCS | 2022 | LNCS 13244, pp. 375–402 | 10.1007/978-3-030-99527-0_20 | https://www.sosy-lab.org/research/bib/Keyword/COMPETITION-ON-SOFTWARE-VERIFICATION-SV-COMP-REPORT.html |
| 1.8 | Dirk Beyer | Competition on Software Verification and Witness Validation: SV-COMP 2023 | TACAS 2023, LNCS | 2023 | LNCS 13994, pp. 495–522 | 10.1007/978-3-031-30820-8_29 | https://link.springer.com/chapter/10.1007/978-3-031-30820-8_29 |
| 1.9 | Dirk Beyer | State of the Art in Software Verification and Witness Validation: SV-COMP 2024 | TACAS 2024 Part III, LNCS | 2024 | LNCS 14572, pp. 299–329 | 10.1007/978-3-031-57256-2_15 | https://link.springer.com/chapter/10.1007/978-3-031-57256-2_15 |
| 1.10 | Dirk Beyer, Jan Strejček | Improvements in Software Verification and Witness Validation: SV-COMP 2025 | TACAS 2025 Part III, LNCS | 2025 | LNCS 15698, pp. 151–186 | 10.1007/978-3-031-90660-2_9 | https://link.springer.com/chapter/10.1007/978-3-031-90660-2_9 |

注记：
- 1.9 已打开 Springer 全文核对（该页参考文献表同时用作第 2、3 类若干条目的核查来源）。1.10 另有 Masaryk 大学研究记录佐证：https://www.muni.cz/en/research/publications/2549737 。
- SV-COMP 2018：无独立报告论文（见上文更正）；结果网站 https://sv-comp.sosy-lab.org/2018/results/results-verified/ 。

## 第 2 类：BenchExec 与可靠基准方法学（8 篇）

| # | 作者 | 题名 | 会议/刊名 | 年份 | 卷期页码 | DOI / arXiv | 核查来源 URL |
|---|---|---|---|---|---|---|---|
| 2.1 | Dirk Beyer, Stefan Löwe, Philipp Wendler | Benchmarking and Resource Measurement | SPIN 2015, LNCS | 2015 | LNCS 9232, pp. 160–178 | 10.1007/978-3-319-23404-5_12 | https://github.com/sosy-lab/benchexec |
| 2.2 | Dirk Beyer, Stefan Löwe, Philipp Wendler | Reliable Benchmarking: Requirements and Solutions | International Journal on Software Tools for Technology Transfer (STTT) | 2019 | 21(1), pp. 1–29 | 10.1007/s10009-017-0469-y | https://github.com/sosy-lab/benchexec |
| 2.3 | Dirk Beyer, Matthias Dangl, Daniel Dietsch, Matthias Heizmann | Correctness Witnesses: Exchanging Verification Results Between Verifiers | FSE 2016 (ACM SIGSOFT FSE) | 2016 | pp. 326–337 | 10.1145/2950290.2950351 | https://link.springer.com/chapter/10.1007/978-3-031-57256-2_15 |
| 2.4 | Dirk Beyer, Matthias Dangl, Daniel Dietsch, Matthias Heizmann, Andreas Stahlbauer | Witness Validation and Stepwise Testification Across Software Verifiers | FSE 2015 | 2015 | pp. 721–733 | 10.1145/2786805.2786867 | https://link.springer.com/chapter/10.1007/978-3-031-57256-2_15 |
| 2.5 | Dirk Beyer, Matthias Dangl, Thomas Lemberger, Michael Tautschnig | Tests from Witnesses: Execution-Based Validation of Verification Results | TAP 2018, LNCS | 2018 | LNCS 10889, pp. 3–23 | 10.1007/978-3-319-92994-1_1 | https://link.springer.com/chapter/10.1007/978-3-031-57256-2_15 |
| 2.6 | Dirk Beyer, Sudeep Kanav | CoVeriTeam: On-Demand Composition of Cooperative Verification Systems | TACAS 2022, LNCS | 2022 | LNCS 13243, pp. 561–579 | 10.1007/978-3-030-99524-9_31 | https://link.springer.com/chapter/10.1007/978-3-031-57256-2_15 |
| 2.7 | Dirk Beyer, Jan Strejček | Case Study on Verification-Witness Validators: Where We Are and Where We Go | SAS 2022, LNCS | 2022 | LNCS 13790, pp. 160–174 | 10.1007/978-3-031-22308-2_8 | https://link.springer.com/chapter/10.1007/978-3-031-57256-2_15 |
| 2.8 | Marcus Gerhold, Arnd Hartmanns | Reproduction Report for SV-COMP 2023 | arXiv 预印本（RRRR 2023 workshop 报告） | 2023 | 无卷期页码（arXiv） | arXiv:2303.06477（10.48550/arXiv.2303.06477） | https://arxiv.org/abs/2303.06477 |

注记：
- 2.1 为 BenchExec 的原始 SPIN 2015 论文；2.2 为其期刊扩展版（2017 年在线发表，2019 年编入 21(1)）。BenchExec 官方仓库的 Literature 一节同时著录两条，著录信息一致。
- 2.3–2.7 经 SV-COMP 2024 报告（Springer 全文）参考文献表核查：该表给出作者、题名、会议、页码与 DOI。投稿前建议再逐条点开 DOI 复核。
- 2.8 为 arXiv 条目（无正式期刊/会议论文集页码）：2023 年 3 月提交，v2 于 2023-03-21；arXiv 页注明在 RRRR 2023 workshop 报告。引用时标注 arXiv。

## 第 3 类：主要获奖工具代表论文（19 篇）

每工具取 1 篇正式发表的代表论文（优先工具本体/奠基论文或其 SV-COMP 参赛版本）。

| # | 作者 | 题名 | 会议/刊名 | 年份 | 卷期页码 | DOI / arXiv | 核查来源 URL |
|---|---|---|---|---|---|---|---|
| 3.1 CPAchecker | Dirk Beyer, M. Erkan Keremoglu | CPAchecker: A Tool for Configurable Software Verification | CAV 2011, LNCS | 2011 | LNCS 6806, pp. 184–190 | 10.1007/978-3-642-22110-1_16 | https://link.springer.com/chapter/10.1007/978-3-642-22110-1_16 |
| 3.2 Ultimate Automizer | Matthias Heizmann, Jürgen Christ, Daniel Dietsch, Evren Ermis, Jochen Hoenicke, Markus Lindenmann, Alexander Nutz, Christian Schilling, Andreas Podelski | Ultimate Automizer with SMTInterpol (Competition Contribution) | TACAS 2013, LNCS | 2013 | LNCS 7795, pp. 641–643 | 10.1007/978-3-642-36742-7_53 | https://vbn.aau.dk/en/publications/ultimate-automizer-with-smtinterpol-competition-contribution/ |
| 3.3 ESBMC | Mikhail Y. R. Gadelha, Felipe R. Monteiro, Jeremy Morse, Lucas C. Cordeiro, Bernd Fischer, Denis A. Nicole | ESBMC 5.0: An Industrial-Strength C Model Checker | ASE 2018 | 2018 | pp. 888–891 | 10.1145/3238147.3240481 | https://eprints.soton.ac.uk/426534/ |
| 3.4 CBMC | Edmund Clarke, Daniel Kroening, Flavio Lerda | A Tool for Checking ANSI-C Programs | TACAS 2004, LNCS | 2004 | LNCS 2988, pp. 168–176 | 10.1007/978-3-540-24730-2_15 | http://www.kroening.com/papers/tacas2004.pdf |
| 3.5 Symbiotic | Marek Chalupa, Vincent Mihalkovič, Anna Řechtáčková, Lukáš Zaoral, Jan Strejček | Symbiotic 9: String Analysis and Backward Symbolic Execution with Loop Folding | TACAS 2022, LNCS | 2022 | LNCS 13244, pp. 462–467 | 10.1007/978-3-030-99527-0_32 | https://link.springer.com/chapter/10.1007/978-3-030-99527-0_32 |
| 3.6 PredatorHP | Petr Peringer, Veronika Šoková, Tomáš Vojnar | PredatorHP Revamped (Not Only) for Interval-Sized Memory Regions and Memory Reallocation | TACAS 2020, LNCS | 2020 | LNCS 12079, pp. 408–412 | 10.1007/978-3-030-45237-7_30 | https://link.springer.com/chapter/10.1007/978-3-030-45237-7_30 |
| 3.7 Goblint | Simmo Saan, Julian Erhard, Michael Schwarz, Stanimir Bozhilov, Karoliine Holter, Sarah Tilscher, Vesal Vojdani, Helmut Seidl | Goblint: Abstract Interpretation for Memory Safety and Termination | TACAS 2024, LNCS | 2024 | LNCS 14572, pp. 381–386 | 10.1007/978-3-031-57256-2_25 | https://link.springer.com/chapter/10.1007/978-3-031-57256-2_15 |
| 3.8 Mopsa | Raphaël Monat, Abdelraouf Ouadjaout, Antoine Miné | Mopsa-C: Modular Domains and Relational Abstract Interpretation for C Programs | TACAS 2023, LNCS | 2023 | LNCS 13994, pp. 565–570 | 10.1007/978-3-031-30820-8_37 | https://link.springer.com/chapter/10.1007/978-3-031-30820-8_37 |
| 3.9 Dartagnan | Natalia Gavrilenko, Hernán Ponce-de-León, Florian Furbach, Keijo Heljanko, Roland Meyer | BMC for Weak Memory Models: Relation Analysis for Compact SMT Encodings | CAV 2019, LNCS | 2019 | LNCS 11561, pp. 355–365 | 10.1007/978-3-030-25540-4_19 | https://link.springer.com/chapter/10.1007/978-3-030-25540-4_19 |
| 3.10 VeriAbs | Priyanka Darke, Sumanth Prabhu, Bharti Chimdyalwar, Avriti Chauhan, Shrawan Kumar, Animesh Basakchowdhury, R. Venkatesh, Advaita Datar, Raveendra Kumar Medicherla | VeriAbs: Verification by Abstraction and Test Generation (Competition Contribution) | TACAS 2018, LNCS | 2018 | LNCS 10806, pp. 457–462 | 10.1007/978-3-319-89963-3_32 | https://link.springer.com/chapter/10.1007/978-3-319-89963-3_32 |
| 3.11 SeaHorn | Arie Gurfinkel, Temesghen Kahsai, Anvesh Komuravelli, Jorge A. Navas | The SeaHorn Verification Framework | CAV 2015, LNCS | 2015 | LNCS 9206, pp. 343–361 | 10.1007/978-3-319-21690-4_20 | https://link.springer.com/chapter/10.1007/978-3-319-21690-4_20 |
| 3.12 AProVE | Thomas Ströder, Cornelius Aschermann, Florian Frohn, Jera Hensel, Jürgen Giesl | AProVE: Termination and Memory Safety of C Programs | TACAS 2015, LNCS | 2015 | LNCS 9035, pp. 417–419 | 10.1007/978-3-662-46681-0_32 | https://link.springer.com/chapter/10.1007/978-3-662-46681-0_31 |
| 3.13 SMACK | Zvonimir Rakamarić, Michael Emmi | SMACK: Decoupling Source Language Details from Verifier Implementations | CAV 2014, LNCS | 2014 | LNCS 8559, pp. 106–113 | 10.1007/978-3-319-08867-9_7 | https://soarlab.org/publications/2014_cav_re/ |
| 3.14 Map2Check | Rafael Menezes, Herbert Rocha, Lucas Cordeiro, Raimundo Barreto | Map2Check Using LLVM and KLEE | TACAS 2018, LNCS | 2018 | LNCS 10806, pp. 437–441 | 10.1007/978-3-319-89963-3_28 | https://link.springer.com/chapter/10.1007/978-3-319-89963-3_32 |
| 3.15 Lazy-CSeq | Omar Inverso, Ermenegildo Tomasco, Bernd Fischer, Salvatore La Torre, Gennaro Parlato | Lazy-CSeq: A Lazy Sequentialization Tool for C (Competition Contribution) | TACAS 2014, LNCS | 2014 | LNCS 8413, pp. 398–401 | 10.1007/978-3-642-54862-8_29 | https://eprints.soton.ac.uk/366335/ |
| 3.16 2LS | Viktor Malík, Štefan Martiček, Peter Schrammel, Mandayam K. Srivas, Tomáš Vojnar, Johanan Wahlang | 2LS: Memory Safety and Non-termination (Competition Contribution) | TACAS 2018, LNCS | 2018 | LNCS 10806, pp. 417–421 | 10.1007/978-3-319-89963-3_24 | https://link.springer.com/chapter/10.1007/978-3-319-89963-3_24 |
| 3.17 PeSCo | Cedric Richter, Heike Wehrheim | PeSCo: Predicting Sequential Combinations of Verifiers (Competition Contribution) | TACAS 2019 Part III, LNCS | 2019 | LNCS 11429, pp. 229–233 | 10.1007/978-3-030-17502-3_19 | https://ris.uni-paderborn.de/record/10095 |
| 3.18 Theta | Tamás Tóth, Ákos Hajdu, András Vörös, Zoltán Micskei, István Majzik | Theta: A Framework for Abstraction Refinement-Based Model Checking | FMCAD 2017 | 2017 | pp. 176–179 | 10.23919/FMCAD.2017.8102257 | https://api.crossref.org/works/10.23919%2FFMCAD.2017.8102257 |
| 3.19 JBMC | Lucas Cordeiro, Pascal Kesseli, Daniel Kroening, Peter Schrammel, Marek Trtík | JBMC: A Bounded Model Checking Tool for Verifying Java Bytecode | CAV 2018, LNCS | 2018 | LNCS 10981, pp. 183–190 | 10.1007/978-3-319-96145-3_10 | https://link.springer.com/chapter/10.1007/978-3-319-96145-3_10 |

注记：
- 3.5 出版社摘要注明 Symbiotic 9 为 SV-COMP 2022 总冠军，可直接支撑「王朝」叙事的引文。
- 3.7 经 SV-COMP 2024 报告参考文献表与 Springer PDF 核查；另有 TACAS 2021 版（LNCS 12652, pp. 438–442, DOI 10.1007/978-3-030-72013-1_28），未重复计数。
- 3.8 的 2018 年 Mopsa 设计论文（Miné、Ouadjaout、Journault，TAPAS'18）在搜索结果中未见 DOI，故改用 TACAS 2023 正式论文（见「查不到清单」）。
- 3.12 另有期刊版：Giesl 等，Analyzing Program Termination and Complexity Automatically with AProVE, Journal of Automated Reasoning 58(1):3–31, 2017, DOI 10.1007/s10817-016-9388-y（经 WST 2025 参考文献表核查到著录信息）；本表取 TACAS 2015 参赛版为代表，未重复计数。投稿时如需期刊版，请点开该 DOI 再核一次作者全表。
- 3.15 另有期刊版：同作者，Bounded Verification of Multi-Threaded Programs via Lazy Sequentialization, ACM TOPLAS 44(1), 1:1–1:50, 2022, DOI 10.1145/3478536（经作者主页与 SV-COMP 2024 报告参考文献表核查）；本表取 TACAS 2014 参赛版，未重复计数。
- 3.2 的配套方法论文：Heizmann、Hoenicke、Podelski, Software Model Checking for People Who Love Automata, CAV 2013, LNCS 8044, pp. 36–52, DOI 10.1007/978-3-642-39799-8_2（经 SV-COMP 2024 报告参考文献表核查），可作 Ultimate 技术扩散的补充引文，未计入 19 篇。
- 3.3 的奠基论文：Cordeiro & Fischer, ICSE 2011, pp. 331–340, DOI 10.1145/1985793.1985839（经 SV-COMP 2024 报告参考文献表核查），未计入 19 篇。

## 第 4 类：竞赛与生态实证研究（9 篇）

| # | 作者 | 题名 | 会议/刊名 | 年份 | 卷期页码 | DOI / arXiv | 核查来源 URL |
|---|---|---|---|---|---|---|---|
| 4.1 | Ezio Bartocci, Dirk Beyer, Paul E. Black, Grigory Fedyukovich, Hubert Garavel, Arnd Hartmanns, Marieke Huisman, Fabrice Kordon, Julian Nagele, Mihaela Sighireanu, Bernhard Steffen, Martin Suda, Geoff Sutcliffe, Tjark Weber, Akihisa Yamada | TOOLympics 2019: An Overview of Competitions in Formal Methods | TACAS 2019 Part III, LNCS | 2019 | LNCS 11429, pp. 3–24 | 10.1007/978-3-030-17502-3_1 | https://research.utwente.nl/en/publications/toolympics-2019-an-overview-of-competitions-in-formal-methods |
| 4.2 | Dirk Beyer, Thomas Lemberger | Six Years Later: Testing vs. Model Checking | International Journal on Software Tools for Technology Transfer (STTT) | 2024 | 26(6), pp. 633–646 | 10.1007/s10009-024-00769-8 | https://d-nb.info/136375226X/34 |
| 4.3 | Dirk Beyer, Thomas Lemberger | Software Verification: Testing vs. Model Checking | HVC 2017, LNCS | 2017 | LNCS 10629, pp. 99–114 | 10.1007/978-3-319-70389-3_7 | https://link.springer.com/chapter/10.1007/978-3-032-22774-4_22 |
| 4.4 | Dirk Beyer | International Competition on Software Testing (Test-Comp) | TACAS 2019 Part III, LNCS | 2019 | LNCS 11429, pp. 167–175 | 10.1007/978-3-030-17502-3_11 | https://www.sosy-lab.org/research/bib/Year/2019.html |
| 4.5 | Carina Alves, Joyce Oliveira, Slinger Jansen | Understanding Governance Mechanisms and Health in Software Ecosystems: A Systematic Literature Review | ICEIS 2017 修订选集, LNBIP | 2018 | LNBIP 321, pp. 517–542 | 10.1007/978-3-319-93375-7_24 | https://research-portal.uu.nl/ws/files/247939868/978-3-319-93375-7_24.pdf |
| 4.6 | Slinger Jansen | Measuring the health of open source software ecosystems: Beyond the scope of project health | Information and Software Technology | 2014 | 56(11), pp. 1508–1519 | 10.1016/j.infsof.2014.04.006 | https://api.openalex.org/works/doi:10.1016%2FJ.INFSOF.2014.04.006 |
| 4.7 | Geir K. Hanssen | A longitudinal case study of an emerging software ecosystem: Implications for practice and theory | Journal of Systems and Software | 2012 | 85(7), pp. 1455–1466 | 10.1016/j.jss.2011.04.020 | https://api.crossref.org/works/10.1016%2FJ.JSS.2011.04.020 |
| 4.8 | Mario Gleirscher, Diego Marmsoler | Formal methods in dependable systems engineering: a survey of professionals from Europe and North America | Empirical Software Engineering | 2020 | 25(6), pp. 4473–4546 | 10.1007/s10664-020-09836-5 | https://link.springer.com/article/10.1007/S10664-020-09836-5 |
| 4.9 | Jim Woodcock, Peter Gorm Larsen, Juan Bicarregui, John Fitzgerald | Formal methods: Practice and experience | ACM Computing Surveys | 2009 | 41(4), Article 19, pp. 1–36 | 10.1145/1592434.1592436 | https://eprint.ncl.ac.uk/158471 |

注记：
- 4.2 即任务所指「SV-COMP 与 Test-Comp 对比 STTT 2025」：期刊卷期为 26(6)（2024 年卷），2025-01-16 在线发表，SoSy-Lab 著录为 2025 年；引用时年份按期刊卷期记 2024 并可注明在线发表 2025。该文复用 SV-COMP 2023 与 Test-Comp 2023 的公开竞赛数据作对比，是本论文「竞赛数据二次分析」定位的直接先例。
- 4.3 为 4.2 的前身研究（六年前的大规模对比），经 Springer 章节参考文献表核查到著录信息；投稿前建议点开 DOI 复核。
- 4.4 另有期刊版：Beyer, First International Competition on Software Testing, STTT, DOI 10.1007/s10009-021-00613-3（本次未核到卷期页码，未计入；见「查不到清单」）。
- 4.5 为系统文献综述（89 项研究、52 个生态健康指标），4.6 给出生态健康度量框架，4.7 为纵向案例研究，三者支撑「工具生态演化」的生态学框架与度量。
- 4.8 为形式化方法采纳的大样本调查（N=216），4.9 为形式化方法工业应用的经典综述（ACM CSUR），支撑「验证技术扩散/采纳」论述。

## 第 5 类：方法学经典（6 篇）

| # | 作者 | 题名 | 刊名/出版社 | 年份 | 卷期页码 | DOI / 标识 | 核查来源 URL |
|---|---|---|---|---|---|---|---|
| 5.1 | Albert O. Hirschman | The Paternity of an Index | The American Economic Review | 1964 | 54(5), pp. 761–762 | JSTOR 1818582（DOI 10.2307/1818582，一来源标注为 inactive） | https://sit.stat.gov.pl/Article/386 |
| 5.2 | Lidia Ceriani, Paolo Verme | The origins of the Gini index: extracts from Variabilità e Mutabilità (1912) by Corrado Gini | The Journal of Economic Inequality | 2012 | 10(3), pp. 421–443 | 10.1007/s10888-011-9188-x | https://link.springer.com/article/10.1007/S10888-011-9188-X |
| 5.3 | E. L. Kaplan, Paul Meier | Nonparametric Estimation from Incomplete Observations | Journal of the American Statistical Association | 1958 | 53(282), pp. 457–481 | 10.1080/01621459.1958.10501452 | https://hero.epa.gov/reference/75292/ |
| 5.4 | D. R. Cox | Regression Models and Life-Tables | Journal of the Royal Statistical Society, Series B (Methodological) | 1972 | 34(2), pp. 187–202（附讨论至 p. 220） | 10.1111/j.2517-6161.1972.tb00899.x | https://academic.oup.com/jrsssb/article/34/2/187/7027194?login=false |
| 5.5 | Everett M. Rogers | Diffusion of Innovations（第 5 版） | Free Press (Simon & Schuster)，图书 | 2003 | 576 页 | ISBN 978-0-7432-2209-9（平装）；电子书 ISBN 9780743258234；无 DOI，出版社/书目页条目 | https://books.google.com/books?id=9U1K5LjUOwEC |
| 5.6 | Frank M. Bass | A New Product Growth for Model Consumer Durables | Management Science | 1969 | 15(5), pp. 215–227 | 10.1287/mnsc.15.5.215 | https://ideas.repec.org/a/inm/ormnsc/v15y1969i5p215-227.html |

注记：
- 5.1 为 HHI 集中度指数的源头文献（Hirschman 1945 年提出、Herfindahl 1950 年博士论文独立提出；Herfindahl 1950 论文未单独核查为可引条目，见「查不到清单」）。引用 HHI 时以 5.1 为经典来源，公式为份额平方和。
- 5.2 提供 Gini 1912 年原著《Variabilità e Mutabilità》中 Gini 指数原始公式的英译摘录；Gini 1912 原著为意大利语图书（C. Cuppini, Bologna），无 DOI，正文引用 Gini 系数时建议引 5.2 并注明原始出处为 Gini (1912)。
- 5.3、5.4 分别为 Kaplan–Meier 乘积极限估计与 Cox 比例风险模型的原始论文，支撑「工具在榜寿命/奖牌王朝存续」的生存分析。5.4 页码：论文正文 187–202，期刊刊出时附讨论全文至 220；引用时记 187–202 即可。
- 5.5 为创新扩散经典著作（首版 1962），支撑采纳者分类与扩散曲线；5.6 为 Bass 扩散模型原始论文，支撑技术扩散的定量建模。

## 查不到 / 未核实清单（如实标注，不计入 52 篇）

1. **SV-COMP 2018 独立报告论文**：查不到，判定不存在（证据见文首更正）。2018 年结果只有竞赛网站 https://sv-comp.sosy-lab.org/2018/results/results-verified/ 。任务假设的「11 篇报告」实际为 10 篇。
2. **Mopsa 2018 设计论文**（Miné、Ouadjaout、Journault，TAPAS'18）：搜索结果未见 DOI，未收录；以 3.8 的 TACAS 2023 论文替代。
3. **Test-Comp 期刊版**（Beyer, First International Competition on Software Testing, STTT, DOI 10.1007/s10009-021-00613-3）：DOI 已见于搜索结果，但卷期页码本次未核到，未收录；以 4.4 的 TACAS 2019 版替代。如需期刊版，点开该 DOI 补核卷期页码后可加入。
4. **「Find, Use, and Conserve Tools for Formal Methods」**（Springer 章节，DOI 10.1007/978-3-032-13711-1_5）：作者与页码本次未核到，未收录。
5. **Herfindahl 1950 博士论文**《Concentration in the U.S. Steel Industry》（Columbia University）：仅在二手文献中见著录，未核查到可引的出版社/机构页，未收录；HHI 以 5.1 Hirschman (1964) 为源头引文。
6. **Gini 1912 原著**《Variabilità e Mutabilità》（C. Cuppini, Bologna）：意大利语图书，无 DOI，未作为独立条目收录；以 5.2 Ceriani & Verme (2012) 的英译摘录为可核查来源。
7. **Beyer & Dangl 策略选择论文**（Strategy Selection for Software Verification Based on Boolean Features, ISoLA 2018, LNCS 11245, pp. 144–159）：仅在 SoSy-Lab 幻灯片中见著录、DOI 未核到，未收录；如需「策略/组合选择」文献可点开 LNCS 11245 补核。

## 计数复核

- 第 1 类 10 篇（1.1–1.10）；第 2 类 8 篇（2.1–2.8）；第 3 类 19 篇（3.1–3.19）；第 4 类 9 篇（4.1–4.9）；第 5 类 6 篇（5.1–5.6）。合计 52 篇。
- 其中 arXiv 条目 1 篇（2.8）；图书条目 1 篇（5.5，无 DOI，标注 ISBN 与书目页）；其余 50 篇均有 DOI（5.1 为 JSTOR 稳定号，DOI 标注 inactive，已如实注明）。
