# YARA-Learning-Labs

Learn YARA one small, safe lab at a time. / Küçük ve güvenli lab çalışmalarıyla adım adım YARA öğrenin.

[English](#english) · [Türkçe](#türkçe)

# English

## About this repository

YARA-Learning-Labs is a learning journal for studying YARA from the fundamentals onward. It is intended both as a personal refresher and as a beginner-friendly guide for anyone following the same path.

Each lab introduces one concept, provides harmless examples, and records the main lessons without pretending to be a complete course.

## What is YARA?

YARA is a rule-based pattern-matching tool used to search files or memory for predefined indicators such as strings, byte patterns, and structural conditions. A rule describes what YARA should look for and the condition that must be true before YARA reports a match.

A YARA match means that a rule's condition was satisfied. It is **not automatically proof that a file is malware**. A match must be interpreted together with the rule's quality, the file's context, and other analysis results.

## Labs

| Lab | Topic | Main idea |
| --- | --- | --- |
| [01 - What is YARA?](labs/01-what-is-yara/notes.md) | Rule fundamentals | `rule`, `strings`, identifiers, and `condition` |
| [02 - Multiple Strings and Conditions](labs/02-multiple-strings-and-conditions/notes.md) | Combining indicators | `and`, `or`, `any of them`, `all of them`, and counted matches |
| [03 - String Modifiers](labs/03-string-modifiers/notes.md) | Matching text variations | `nocase`, `ascii`, and `wide` |
| [04 - Hexadecimal Strings](labs/04-hexadecimal-strings/notes.md) | Matching raw bytes | Exact byte sequences and `??` wildcards |
| [05 - Rule Metadata](labs/05-rule-metadata/notes.md) | Describing and organizing rules | `meta` fields and the difference between description and detection logic |
| [06 - Regular Expressions](labs/06-regular-expressions/notes.md) | Matching variable text patterns | Regex basics, repetition ranges, and combining regex with conditions |
| [07 - File Size and Header Checks](labs/07-file-size-and-headers/notes.md) | Structural conditions | `filesize`, `uint16(0)`, offsets, and simple header checks |
| [08 - PE Module Basics](labs/08-pe-module-basics/notes.md) | PE-aware conditions | `import "pe"`, section count, architecture, and combining parsed PE data with raw header checks |
| [09 - PE Imports and Sections](labs/09-pe-imports-and-sections/notes.md) | PE structure inspection | `pe.imports()`, section metadata, and structure-aware filtering |
| [10 - PE Entry Point and Section Flags](labs/10-pe-entry-point-and-section-flags/notes.md) | Entry point and permissions | `pe.entry_point`, `pe.section_index()`, and `SECTION_MEM_EXECUTE` |
| [11 - Rule Testing Workflow](labs/11-rule-testing-workflow/notes.md) | Testing and validation | Positive/negative samples, recursive scans, and inspecting matching strings |
| [12 - Match Counts and Offsets](labs/12-match-counts-and-offsets/notes.md) | Match position and frequency | `#identifier`, `@identifier[n]`, and positional conditions |
| [13 - String Sets and Threshold Conditions](labs/13-string-sets-and-thresholds/notes.md) | Grouping indicators | Prefix groups, `n of (...)`, and threshold-based conditions |
| [14 - Rule References and Private Helper Rules](labs/14-rule-references-and-private-helpers/notes.md) | Modular rule logic | Rule references, `private rule`, and reusable helper conditions |
| [15 - ELF Module Basics](labs/15-elf-module-basics/notes.md) | ELF-aware detection | `import "elf"`, ELF type, architecture, entry point, and structure-aware conditions |
| [16 - External Variables, Tags and Rule Organization](labs/16-external-variables-tags-and-organization/notes.md) | Rule-set organization | External variables, tags, scan configuration, and reproducible workflows |
| [17 - Include Files, Modular Rule Sets and Dependencies](labs/17-includes-modular-rules-and-dependencies/notes.md) | Multi-file rule organization | `include`, shared helpers, dependencies, runbooks, and packaging |
| [18 - Rule Quality, False Positives and Performance](labs/18-rule-quality-performance-and-test-corpus/notes.md) | Detection quality | False positives/negatives, selectivity, thresholds, benign corpora, regression tests, and local timing |
| [19 - Math Module: Entropy, Byte Windows and Detection Confidence](labs/19-math-entropy-and-windowed-analysis/notes.md) | Byte statistics and rule testing | `math.entropy`, bounded windows, synthetic samples, FP/FN analysis |
| [20 - Detection Metrics, Corpus Labels and Regression Testing](labs/20-detection-testing-metrics-and-regression/notes.md) | Testing and metrics | Confusion matrix, precision/recall, labeled corpus and automated YARA regression |
| [21 - Byte Positions, File Structure and Boundary-Case Testing](labs/21-byte-positions-file-structure-and-boundary-tests/notes.md) | Positional rules | `at`, `in`, size gates, negative samples and regression |
| [22 - PE/ELF Format Detection, Structural Indicators and Regression](labs/22-pe-elf-structure-and-regression/notes.md) | Multi-format training | PE/ELF parser modules, benign controls and regression |
| [23 - ASCII and Wide String Detection with Regression Fixtures](labs/23-23-ascii-wide-encoding-and-regression/notes.md) | Encoding and testing | ASCII, wide, corpus fixtures and negative testing |
| [24 - Rule Namespaces and Multi-Ruleset Regression Testing](labs/24-rule-namespaces-and-multi-ruleset-testing/notes.md) | Multi-rule testing | Rule organization and reproducible test fixtures |
| [25 - Corpus Quality, Near-Miss Rules and Regression Gates](labs/25-corpus-quality-and-regression/notes.md) | Rule validation | Near misses, quality and corpus regression |
| [26 - YARA Match Explanation, Metadata and Validation](labs/26-yara-metadata-and-explainable-matches/notes.md) | Rule validation | Metadata and matching evidence |
| [27 - Hex Patterns, Bounded Jumps and Negative Testing](labs/27-hex-jumps-and-bounded-patterns/notes.md) | Hex patterns | Bounded jumps and negative tests |
| [28 - File Signatures, Offset Constraints and False Positive Control](labs/28-file-signatures-offsets-and-false-positives/notes.md) | File signature checks | Offsets and contextual indicators |
| [29 - String Count And Offset Correlation](labs/29-string-count-and-offset-correlation/notes.md) | String Count And Offset Correlation | Safe examples and hands-on practice |
| [30 - Nocase Wide And Encoding Variants](labs/30-nocase-wide-and-encoding-variants/notes.md) | Nocase Wide And Encoding Variants | Safe examples and hands-on practice |
| [Bonus 30 - Rule Quality And False Positive Testing](labs/30-rule-quality-and-false-positive-testing/notes.md) | Rule Quality And False Positive Testing | Safe examples and hands-on practice |
| [31 - String Sets And N Of Conditions](labs/31-string-sets-and-n-of-conditions/notes.md) | String Sets And N Of Conditions | Safe examples and hands-on practice |
| [32 - Not Conditions And Benign Marker Exclusions](labs/32-not-conditions-and-benign-marker-exclusions/notes.md) | Not Conditions And Benign Marker Exclusions | Safe examples and hands-on practice |
| [33 - Private Rules And Composition](labs/33-private-rules-and-composition/notes.md) | Private Rules And Composition | Safe examples and hands-on practice |
| [34 - Bounded Regular Expressions](labs/34-bounded-regular-expressions/notes.md) | Bounded Regular Expressions | Safe examples and hands-on practice |
| [35 - XOR Modifier And Single Byte Encoded Strings](labs/35-xor-modifier-and-single-byte-encoded-strings/notes.md) | XOR Modifier And Single Byte Encoded Strings | Safe examples and hands-on practice |
| [36 - Cheap Conditions First Filesize And Header Gates](labs/36-cheap-conditions-first-filesize-and-header-gates/notes.md) | Cheap Conditions First Filesize And Header Gates | Safe examples and hands-on practice |
| [37 - Hex Alternatives And Wildcards](labs/37-hex-alternatives-and-wildcards/notes.md) | Hex Alternatives And Wildcards | Safe examples and hands-on practice |
| [38 - For Loops Over String Occurrences](labs/38-for-loops-over-string-occurrences/notes.md) | For Loops Over String Occurrences | Safe examples and hands-on practice |
| [39 - Base64 Modifier For Encoded Strings](labs/39-base64-modifier-for-encoded-strings/notes.md) | Base64 Modifier For Encoded Strings | Safe examples and hands-on practice |
| [40 - Global Rules For Scoped Scanning](labs/40-global-rules-for-scoped-scanning/notes.md) | Global Rules For Scoped Scanning | Safe examples and hands-on practice |
| [41 - Integer Reads And Endianness](labs/41-integer-reads-and-endianness/notes.md) | Integer Reads And Endianness | Safe examples and hands-on practice |
| [42 - Filesize Units And Size Boundaries](labs/42-filesize-units-and-size-boundaries/notes.md) | Filesize Units And Size Boundaries | Safe examples and hands-on practice |
| [43 - Fullword Modifier And Word Boundaries](labs/43-fullword-modifier-and-word-boundaries/notes.md) | Fullword Modifier And Word Boundaries | Safe examples and hands-on practice |
| [44 - YARA Regression with Negative Corpus and Near Misses](labs/44-rule-regression-negative-corpus/notes.md) | Regression | Synthetic positive/negative corpus and near-miss controls |

| [45 - Rule Revisions and Metric Regression](labs/45-rule-revisions-and-metric-regression/notes.md) | Rule quality | Same corpus, two rule versions, precision/recall |
| [46 - Holdout Corpora and Rule Overfitting](labs/46-holdout-corpus-and-overfitting/notes.md) | Holdout evaluation | Synthetic train/test split and regression checks |
| [47 - Near-Duplicate Leakage in YARA Evaluation](labs/47-near-duplicate-leakage-in-yara-evaluation/notes.md) | Evaluation integrity | Train/holdout overlap and deduplication |
| [48 - YARA Thresholds, Recall and False Positives](labs/48-rule-threshold-tradeoffs-and-false-positives/notes.md) | Threshold design | Three string thresholds on one fixed synthetic corpus |
| [49 - Class Imbalance and Base Rates](labs/49-base-rate-and-class-imbalance-in-rule-evaluation/notes.md) | Evaluation methodology | Synthetic balanced vs rare-positive confusion matrices |
| [50 - Stratified YARA Evaluation and Hidden False Positives](labs/50-stratified-rule-evaluation-and-hidden-false-positives/notes.md) | Evaluation methodology | Stratified harmless rule checks |
| [51 - Rule Overlap and Sample-Level Metrics](labs/51-rule-overlap-alert-deduplication-and-sample-metrics/notes.md) | Detection engineering | Eight rule alerts across four unique samples |
| [52 - Content-Hash Deduplication and Alert Counts](labs/52-content-hash-deduplication-and-alert-counts/notes.md) | Detection engineering | Rule matches vs flagged files vs unique contents |
| [53 - Event Identity and Time-Window Deduplication](labs/53-event-identity-time-windows-and-alert-deduplication/notes.md) | Alert engineering | Compare raw, event, content and time-bucket counts |
| [54 - Delayed Events and Conflicting IDs](labs/54-delayed-events-conflicting-ids-and-alert-deduplication/notes.md) | Alert engineering | Replay and conflicting record accounting |
| [55 - Event-Time Watermarks and Late Alert Reconciliation](labs/55-event-time-watermarks-and-late-alert-reconciliation/notes.md) | Alert engineering | Event-time watermark and late evidence retention |
| [56 - Watermark Finalization and Late Evidence](labs/56-watermark-finalization-and-late-evidence-reconciliation/notes.md) | Alert engineering | Revise prior counts for late observations |
| [57 - Versioned Alert Snapshots and Late Corrections](labs/57-versioned-alert-snapshots-and-late-corrections/notes.md) | Alert engineering | Revisioned counts for late evidence |
| [58 - Rule-Version Pinning and Alert Comparison](labs/58-rule-version-pinning-and-alert-comparison/notes.md) | Detection engineering | Compare pinned rules on the same safe batch |
| [59 - Canary Rule Rollout and Regression Gates](labs/59-yara-canary-rule-rollout-and-regression-gates/notes.md) | Detection engineering | Pin three harmless rulesets and gate changes |
| [60 - Canary Holdout and Labeled Regression Corpus](labs/60-canary-holdout-and-labeled-regression-corpus/notes.md) | Detection engineering | Separate development and holdout results |
| [61 - Practice Day: Labeled Corpus and Detection Metrics](labs/61-labeled-corpus-metrics-practice/notes.md) | Detection metrics | Confusion matrices and 24 sample evaluations |
| [62 - Corpus Duplicates and Metric Weighting](labs/62-corpus-duplicates-and-metric-weighting/notes.md) | Detection metrics | Observation versus unique-content metrics |
| [63 - Grouped Holdout and Corpus Label Conflicts](labs/63-grouped-holdout-and-label-conflicts/notes.md) | Corpus integrity | Detect split overlap and inconsistent labels |
| [64 - Per-Group Detection Metrics and Aggregate Bias](labs/64-per-group-detection-metrics/notes.md) | Detection metrics | Compare pooled and per-group metrics |
| [65 - Per-Group Macro and Micro Detection Averages](labs/65-per-group-macro-and-micro-averages/notes.md) | Detection metrics | Macro and micro recall |
| [66 - Per-Group Metric Support and Undefined Rates](labs/66-per-group-metric-support-and-undefined-rates/notes.md) | Detection metrics | Undefined rates and support |
| [67 - Recall Confidence and Small Corpora](labs/67-recall-confidence-and-small-corpora/notes.md) | Detection metrics | Wilson confidence interval |
| [68 - Paired Detection Regression Metrics](labs/68-paired-detection-regression-metrics/notes.md) | Detection metrics | Paired regression |
| [69 - Paired Regression Error Categories](labs/69-paired-regression-error-categories/notes.md) | Detection metrics | Error categories |
| [70 - Regression Confusion Matrix Deltas](labs/70-regression-confusion-matrix-deltas/notes.md) | Detection metrics | Metric comparison |
| [71 - Regression Metric Denominators](labs/71-regression-metric-denominators/notes.md) | Detection metrics | Metric comparison |
| [72 - Paired Recall and Scan Error Coverage](labs/72-paired-recall-and-scan-error-coverage/notes.md) | Detection metrics | Scan error coverage |

Future labs will continue gradually with more advanced rule composition, modules, validation, and detection-engineering exercises.

## Repository structure

```text
YARA-Learning-Labs/
├── README.md
├── labs/
│   ├── 01-what-is-yara/
│   ├── 02-multiple-strings-and-conditions/
│   ├── 03-string-modifiers/
│   ├── 04-hexadecimal-strings/
│   ├── 05-rule-metadata/
│   ├── 06-regular-expressions/
│   ├── 07-file-size-and-headers/
│   ├── 08-pe-module-basics/
│   ├── 09-pe-imports-and-sections/
│   ├── 10-pe-entry-point-and-section-flags/
│   ├── 11-rule-testing-workflow/
│   ├── 12-match-counts-and-offsets/
│   ├── 13-string-sets-and-thresholds/
│   ├── 14-rule-references-and-private-helpers/
│   ├── 15-elf-module-basics/
│   ├── 16-external-variables-tags-and-organization/
│   ├── 17-includes-modular-rules-and-dependencies/
│   ├── 18-rule-quality-performance-and-test-corpus/
│   ├── 19-math-entropy-and-windowed-analysis/
│   ├── 20-detection-testing-metrics-and-regression/
│   └── 21-byte-positions-file-structure-and-boundary-tests/
├── resources.md
└── LICENSE
```

Start with Lab 01 and continue in order. Each lab adds one small concept and keeps the samples harmless and easy to inspect.

## Safety note

The current labs use only harmless practice text and locally generated test data. They contain no malware sample, offensive payload, or rule for an active malicious campaign. Do not treat unknown files as safe merely because a YARA scan returns no match, and analyze suspicious material only in an appropriately isolated environment.

## References / Credits

- [Official YARA documentation](https://yara.readthedocs.io/en/latest/) is the primary reference for YARA concepts and syntax.
- [ZAYOTEM Malware Analysis Feed](https://github.com/ZAYOTEM/malware-analysis-feed) was consulted as one learning reference for seeing how YARA rules can be organized around analysis cases. That project is MIT-licensed: Copyright (c) 2022 ZAYOTEM.

The explanations, lab structure, practice rules, and samples in this repository were written specifically for YARA-Learning-Labs. No ZAYOTEM malware samples, scripts, or rules are redistributed here. See [resources.md](resources.md) for more detail.

# Türkçe

## Bu repo hakkında

YARA-Learning-Labs, YARA'yı temelden başlayarak öğrenmek için tutulan bir öğrenme günlüğüdür. Hem kişisel olarak bilgileri tazelemek hem de aynı yolu izleyen yeni başlayanlara anlaşılır bir rehber sunmak amacıyla hazırlanmıştır.

Her lab tek bir kavramı tanıtır, zararsız örnekler sunar ve eksiksiz bir kurs olduğu iddiasına girmeden temel çıkarımları kaydeder.

## YARA nedir?

YARA, dosya veya bellek içinde önceden tanımlanmış string, byte pattern ve yapısal koşullar gibi göstergeleri aramak için kullanılan kural tabanlı bir pattern-matching aracıdır. Bir rule, YARA'nın neyi arayacağını ve eşleşme bildirmesi için hangi koşulun doğru olması gerektiğini tanımlar.

Bir YARA eşleşmesi, rule içindeki koşulun sağlandığını gösterir. Bir dosyanın malware olduğunun **tek başına kanıtı değildir**. Eşleşme; rule'un kalitesi, dosyanın bağlamı ve diğer analiz sonuçlarıyla birlikte değerlendirilmelidir.

## Lab'ler

| Lab | Konu | Ana fikir |
| --- | --- | --- |
| [01 - YARA Nedir?](labs/01-what-is-yara/notes.md) | Rule temelleri | `rule`, `strings`, tanımlayıcılar ve `condition` |
| [02 - Birden Fazla String ve Koşullar](labs/02-multiple-strings-and-conditions/notes.md) | Göstergeleri birleştirmek | `and`, `or`, `any of them`, `all of them` ve sayısal eşleşmeler |
| [03 - String Modifier'ları](labs/03-string-modifiers/notes.md) | Metin gösterimlerini eşleştirmek | `nocase`, `ascii` ve `wide` |
| [04 - Hexadecimal String'ler](labs/04-hexadecimal-strings/notes.md) | Ham byte eşleştirmek | Tam byte dizileri ve `??` wildcard'ları |
| [05 - Rule Metadata](labs/05-rule-metadata/notes.md) | Rule'ları açıklamak ve düzenlemek | `meta` alanları ile açıklama ve detection mantığı arasındaki fark |
| [06 - Regular Expression'lar](labs/06-regular-expressions/notes.md) | Değişken metin pattern'larını eşleştirmek | Regex temelleri, tekrar aralıkları ve regex'i condition ile birleştirmek |
| [07 - Dosya Boyutu ve Header Kontrolleri](labs/07-file-size-and-headers/notes.md) | Yapısal koşullar | `filesize`, `uint16(0)`, offset ve basit header kontrolleri |
| [08 - PE Module Temelleri](labs/08-pe-module-basics/notes.md) | PE-aware koşullar | `import "pe"`, section sayısı, mimari ve parse edilmiş PE verisini ham header kontrolleriyle birleştirmek |
| [09 - PE Import'ları ve Section'lar](labs/09-pe-imports-and-sections/notes.md) | PE yapısını incelemek | `pe.imports()`, section metadata'sı ve structure-aware filtreleme |
| [10 - PE Entry Point ve Section Bayrakları](labs/10-pe-entry-point-and-section-flags/notes.md) | Entry point ve izinler | `pe.entry_point`, `pe.section_index()` ve `SECTION_MEM_EXECUTE` |
| [11 - Rule Test İş Akışı](labs/11-rule-testing-workflow/notes.md) | Test ve doğrulama | Pozitif/negatif örnekler, recursive tarama ve eşleşen stringleri inceleme |
| [12 - Eşleşme Sayıları ve Offsetler](labs/12-match-counts-and-offsets/notes.md) | Eşleşme konumu ve sıklığı | `#identifier`, `@identifier[n]` ve positional condition'lar |
| [13 - String Grupları ve Threshold Koşulları](labs/13-string-sets-and-thresholds/notes.md) | Indicator gruplama | Prefix grupları, `n of (...)` ve threshold tabanlı condition'lar |
| [14 - Rule Referansları ve Private Helper Rule'lar](labs/14-rule-references-and-private-helpers/notes.md) | Modüler rule mantığı | Rule reference, `private rule` ve reusable helper condition'lar |
| [15 - ELF Module Temelleri](labs/15-elf-module-basics/notes.md) | ELF-aware detection | `import "elf"`, ELF type, architecture, entry point ve structure-aware condition'lar |
| [16 - External Variable, Tag ve Rule Organizasyonu](labs/16-external-variables-tags-and-organization/notes.md) | Rule-set organizasyonu | External variable, tag, scan configuration ve reproducible workflow |
| [17 - Include Dosyaları ve Modüler Rule Setleri](labs/17-includes-modular-rules-and-dependencies/notes.md) | Multi-file rule organizasyonu | `include`, shared helper, dependency, runbook ve packaging |
| [18 - Rule Kalitesi, False Positive ve Performance](labs/18-rule-quality-performance-and-test-corpus/notes.md) | Detection quality | False positive/negative, selectivity, threshold, benign corpus, regression ve local timing |
| [19 - Math Modülü: Entropy, Byte Window ve Tespit Güvenilirliği](labs/19-math-entropy-and-windowed-analysis/notes.tr.md) | Byte istatistiği ve rule testi | `math.entropy`, pencere ölçümü, sentetik test ve FP/FN yorumu |
| [20 - Tespit Metrikleri, Corpus Etiketleri ve Regression Test](labs/20-detection-testing-metrics-and-regression/notes.tr.md) | Test ve metrikler | Confusion matrix, precision/recall, etiketli corpus ve YARA regression otomasyonu |
| [21 - Byte Konumları, Dosya Yapısı ve Sınır Değeri Testleri](labs/21-byte-positions-file-structure-and-boundary-tests/notes.tr.md) | Konum tabanlı tespit | `at`, `in`, sınır kontrolleri ve regression |
| [22 - PE/ELF Yapısal Tespit ve Regression](labs/22-pe-elf-structure-and-regression/notes.tr.md) | Yapısal doğrulama | PE/ELF modülleri ve testler |
| [23 - ASCII ve Wide String Tespiti ve Regresyon Örnekleri](labs/23-23-ascii-wide-encoding-and-regression/notes.tr.md) | Kodlama ve test | ASCII, wide, corpus ve negatif test |
| [24 - Kural İsim Alanları ve Çoklu Kural Kümesi Regresyon Testleri](labs/24-rule-namespaces-and-multi-ruleset-testing/notes.tr.md) | Çoklu kural testi | Kural düzeni ve tekrar üretilebilir test örnekleri |
| [25 - Veri Kümesi Kalitesi, Yakın Eşleşmeler ve Regresyon Kontrolleri](labs/25-corpus-quality-and-regression/notes.tr.md) | Kural doğrulama | Yakın eşleşme, kalite ve regresyon |
| [26 - YARA Eşleşme Açıklamaları, Metadata ve Doğrulama](labs/26-yara-metadata-and-explainable-matches/notes.tr.md) | Kural doğrulama | Metadata ve eşleşme kanıtları |
| [27 - Hex Patternleri, Sınırlı Atlama ve Negatif Test](labs/27-hex-jumps-and-bounded-patterns/notes.tr.md) | Hex örüntüler | Sınırlı atlama ve negatif test |
| [28 - Dosya İmzaları, Offset Sınırları ve Yanlış Pozitif Kontrolü](labs/28-file-signatures-offsets-and-false-positives/notes.tr.md) | Dosya imzaları | Offset ve bağlamsal göstergeler |
| [29 - String Count And Offset Correlation](labs/29-string-count-and-offset-correlation/notes.tr.md) | String Count And Offset Correlation | Zararsız örnekler ve pratik |
| [30 - Nocase Wide And Encoding Variants](labs/30-nocase-wide-and-encoding-variants/notes.tr.md) | Nocase Wide And Encoding Variants | Zararsız örnekler ve pratik |
| [Ek 30 - Rule Quality And False Positive Testing](labs/30-rule-quality-and-false-positive-testing/notes.tr.md) | Rule Quality And False Positive Testing | Zararsız örnekler ve pratik |
| [31 - String Sets And N Of Conditions](labs/31-string-sets-and-n-of-conditions/notes.tr.md) | String Sets And N Of Conditions | Zararsız örnekler ve pratik |
| [32 - Not Conditions And Benign Marker Exclusions](labs/32-not-conditions-and-benign-marker-exclusions/notes.tr.md) | Not Conditions And Benign Marker Exclusions | Zararsız örnekler ve pratik |
| [33 - Private Rules And Composition](labs/33-private-rules-and-composition/notes.tr.md) | Private Rules And Composition | Zararsız örnekler ve pratik |
| [34 - Bounded Regular Expressions](labs/34-bounded-regular-expressions/notes.tr.md) | Bounded Regular Expressions | Zararsız örnekler ve pratik |
| [35 - XOR Modifier And Single Byte Encoded Strings](labs/35-xor-modifier-and-single-byte-encoded-strings/notes.tr.md) | XOR Modifier And Single Byte Encoded Strings | Zararsız örnekler ve pratik |
| [36 - Cheap Conditions First Filesize And Header Gates](labs/36-cheap-conditions-first-filesize-and-header-gates/notes.tr.md) | Cheap Conditions First Filesize And Header Gates | Zararsız örnekler ve pratik |
| [37 - Hex Alternatives And Wildcards](labs/37-hex-alternatives-and-wildcards/notes.tr.md) | Hex Alternatives And Wildcards | Zararsız örnekler ve pratik |
| [38 - For Loops Over String Occurrences](labs/38-for-loops-over-string-occurrences/notes.tr.md) | For Loops Over String Occurrences | Zararsız örnekler ve pratik |
| [39 - Base64 Modifier For Encoded Strings](labs/39-base64-modifier-for-encoded-strings/notes.tr.md) | Base64 Modifier For Encoded Strings | Zararsız örnekler ve pratik |
| [40 - Global Rules For Scoped Scanning](labs/40-global-rules-for-scoped-scanning/notes.tr.md) | Global Rules For Scoped Scanning | Zararsız örnekler ve pratik |
| [41 - Integer Reads And Endianness](labs/41-integer-reads-and-endianness/notes.tr.md) | Integer Reads And Endianness | Zararsız örnekler ve pratik |
| [42 - Filesize Units And Size Boundaries](labs/42-filesize-units-and-size-boundaries/notes.tr.md) | Filesize Units And Size Boundaries | Zararsız örnekler ve pratik |
| [43 - Fullword Modifier And Word Boundaries](labs/43-fullword-modifier-and-word-boundaries/notes.tr.md) | Fullword Modifier And Word Boundaries | Zararsız örnekler ve pratik |
| [44 - Negatif Veri Kümesi ve Yakın Eşleşmelerle YARA Regresyonu](labs/44-rule-regression-negative-corpus/notes.tr.md) | Regresyon | Pozitif/negatif sentetik test kümesi |\n\n| [45 - Kural Sürümleri ve Metrik Regresyonu](labs/45-rule-revisions-and-metric-regression/notes.tr.md) | Kural kalitesi | Aynı örnekler, iki kural, kesinlik/duyarlılık |
| [46 - Ayrı Test Kümesi ve Aşırı Uyum](labs/46-holdout-corpus-and-overfitting/notes.tr.md) | Holdout değerlendirme | Sentetik eğitim/test ayrımı |
| [47 - YARA Değerlendirmesinde Benzer Örnek Sızıntısı](labs/47-near-duplicate-leakage-in-yara-evaluation/notes.tr.md) | Veri sızıntısı | Eğitim ve holdout benzer örnek kontrolü |
| [48 - YARA Eşik Değerleri ve Yanlış Pozitifler](labs/48-rule-threshold-tradeoffs-and-false-positives/notes.tr.md) | Eşik tasarımı | Aynı sentetik kümede üç kuralın karşılaştırılması |
| [49 - YARA Temel Oran ve Sınıf Dengesizliği](labs/49-base-rate-and-class-imbalance-in-rule-evaluation/notes.tr.md) | Ölçüm yöntemi | Dengeli ve nadir pozitif kümelerde TP/FP karşılaştırması |
| [50 - Gruplara Göre YARA Performansı](labs/50-stratified-rule-evaluation-and-hidden-false-positives/notes.tr.md) | Katmanlı değerlendirme | İki grupta FP farkı |
| [51 - YARA Kural Çakışmaları ve Alarm Tekilleştirme](labs/51-rule-overlap-alert-deduplication-and-sample-metrics/notes.tr.md) | Alarm tekilleştirme | Kural eşleşmesi ve benzersiz dosya farkı |
| [52 - İçerik Hash'i ile Alarm Tekilleştirme](labs/52-content-hash-deduplication-and-alert-counts/notes.tr.md) | Alarm metrikleri | Dosya, eşleşme ve benzersiz içerik |
| [53 - Olay Kimliği ve Zaman Penceresinde Alarm Tekilleştirme](labs/53-event-identity-time-windows-and-alert-deduplication/notes.tr.md) | Olay birleştirme | Hash, olay ID ve makine/zaman farkları |
| [54 - Geciken Olay ve Kimlik Çakışması](labs/54-delayed-events-conflicting-ids-and-alert-deduplication/notes.tr.md) | Alarm korelasyonu | Event ve ingestion zamanı, çelişkili olaylar |
| [55 - Watermark ile Geciken Alarm Uzlaştırma](labs/55-event-time-watermarks-and-late-alert-reconciliation/notes.tr.md) | Olay akışı | Gecikmiş ve çelişkili alarm kayıtları |
| [56 - Watermark Kapanışı ve Geç Kanıt Uzlaştırma](labs/56-watermark-finalization-and-late-evidence-reconciliation/notes.tr.md) | Olay akışı | Finalize edilmiş zaman aralığının tekrar değerlendirilmesi |
| [57 - Sürümlü Alarm Özetleri ve Geç Düzeltmeler](labs/57-versioned-alert-snapshots-and-late-corrections/notes.tr.md) | Olay akışı | Kapanan zaman aralıklarında sürümlü düzeltme |
| [58 - Kural Sürümü ve Alarm Karşılaştırma](labs/58-rule-version-pinning-and-alert-comparison/notes.tr.md) | Alarm sürümü | Aynı corpus üzerinde V1/V2 YARA analizi |
| [59 - Canary Kural Yayını ve Regresyon Kontrolü](labs/59-yara-canary-rule-rollout-and-regression-gates/notes.tr.md) | Detection engineering | YARA V1/V2/V3 canary kararları |
| [60 - Canary Holdout ve Etiketli Regresyon Kümesi](labs/60-canary-holdout-and-labeled-regression-corpus/notes.tr.md) | Detection engineering | Ayrı geliştirme ve holdout ölçümü |
| [61 - Uygulama Günü: Etiketli Veri Kümesi ve Tespit Metrikleri](labs/61-labeled-corpus-metrics-practice/notes.tr.md) | Tespit metrikleri | Karışıklık matrisi ve 24 örnek değerlendirmesi |
| [62 - Veri Kümesi Tekrarları ve Metrik Ağırlıkları](labs/62-corpus-duplicates-and-metric-weighting/notes.tr.md) | Tespit metrikleri | Gözlem ve benzersiz içerik ölçümü |
| [63 - Gruplu Holdout ve Veri Etiketi Çelişkileri](labs/63-grouped-holdout-and-label-conflicts/notes.tr.md) | Veri bütünlüğü | Küme örtüşmesi ve etiket çelişkisi |
| [64 - Grup Bazlı Tespit Metrikleri ve Toplam Yanlılığı](labs/64-per-group-detection-metrics/notes.tr.md) | Tespit metrikleri | Grup bazlı ve toplam metrikler |
| [65 - Grup Bazında Makro ve Mikro Tespit Ortalamaları](labs/65-per-group-macro-and-micro-averages/notes.tr.md) | Tespit metrikleri | Makro ve mikro recall |
| [66 - Grup Metrik Desteği ve Tanımsız Oranlar](labs/66-per-group-metric-support-and-undefined-rates/notes.tr.md) | Tespit metrikleri | Tanımsız oranlar ve destek |
| [67 - Recall Güven Aralığı ve Küçük Korpuslar](labs/67-recall-confidence-and-small-corpora/notes.tr.md) | Tespit metrikleri | Wilson güven aralığı |
| [68 - Eşleştirilmiş Tespit Regresyon Metrikleri](labs/68-paired-detection-regression-metrics/notes.tr.md) | Tespit metrikleri | Eşleştirilmiş regresyon |
| [69 - Eşleştirilmiş Regresyonda Hata Sınıfları](labs/69-paired-regression-error-categories/notes.tr.md) | Tespit metrikleri | Hata sınıfları |
| [70 - Regresyon karışıklık matrisi farkları](labs/70-regression-confusion-matrix-deltas/notes.tr.md) | Tespit metrikleri | Metrik karşılaştırma |
| [71 - Regresyon metriklerinde paydalar](labs/71-regression-metric-denominators/notes.tr.md) | Tespit metrikleri | Metrik karşılaştırma |
| [72 - Eşleştirilmiş Recall ve Tarama Hatası Kapsaması](labs/72-paired-recall-and-scan-error-coverage/notes.tr.md) | Tespit metrikleri | Tarama hatası ve kapsama |

İlerleyen lab'lerde daha gelişmiş rule composition, module kullanımı, validation ve detection-engineering çalışmaları adım adım eklenecektir.

## Repo yapısı

```text
YARA-Learning-Labs/
├── README.md
├── labs/
│   ├── 01-what-is-yara/
│   ├── 02-multiple-strings-and-conditions/
│   ├── 03-string-modifiers/
│   ├── 04-hexadecimal-strings/
│   ├── 05-rule-metadata/
│   ├── 06-regular-expressions/
│   ├── 07-file-size-and-headers/
│   ├── 08-pe-module-basics/
│   ├── 09-pe-imports-and-sections/
│   ├── 10-pe-entry-point-and-section-flags/
│   ├── 11-rule-testing-workflow/
│   ├── 12-match-counts-and-offsets/
│   ├── 13-string-sets-and-thresholds/
│   ├── 14-rule-references-and-private-helpers/
│   ├── 15-elf-module-basics/
│   ├── 16-external-variables-tags-and-organization/
│   ├── 17-includes-modular-rules-and-dependencies/
│   ├── 18-rule-quality-performance-and-test-corpus/
│   ├── 19-math-entropy-and-windowed-analysis/
│   ├── 20-detection-testing-metrics-and-regression/
│   └── 21-byte-positions-file-structure-and-boundary-tests/
├── resources.md
└── LICENSE
```

Lab 01'den başlayıp sırayla ilerleyin. Her lab tek bir yeni kavram ekler ve örnekleri zararsız, kolay incelenebilir halde tutar.

## Güvenlik notu

Mevcut lab'ler yalnızca zararsız alıştırma metinleri ve yerel olarak oluşturulan test verileri kullanır. Malware örneği, saldırı amaçlı payload veya etkin bir zararlı kampanyaya yönelik rule içermez. Bir YARA taramasının eşleşme bulmaması, bilinmeyen bir dosyanın güvenli olduğu anlamına gelmez. Şüpheli materyalleri yalnızca uygun şekilde izole edilmiş bir ortamda inceleyin.

## Kaynaklar / Teşekkür

- YARA kavramları ve söz dizimi için birincil kaynak [resmî YARA dokümantasyonudur](https://yara.readthedocs.io/en/latest/).
- YARA rule'larının analiz vakaları etrafında nasıl düzenlenebildiğini görmek için öğrenme kaynaklarından biri olarak [ZAYOTEM Malware Analysis Feed](https://github.com/ZAYOTEM/malware-analysis-feed) incelenmiştir. Bu proje MIT lisanslıdır: Copyright (c) 2022 ZAYOTEM.

Bu repodaki açıklamalar, lab yapısı, alıştırma rule'ları ve örnek dosyalar YARA-Learning-Labs için özel olarak yazılmıştır. ZAYOTEM'e ait malware örnekleri, script'ler veya rule'lar burada yeniden dağıtılmamaktadır. Ayrıntılar için [resources.md](resources.md) dosyasına bakın.

## Latest lab

- **Lab 72 — Paired Recall and Scan Error Coverage**
- [English notes](labs/72-paired-recall-and-scan-error-coverage/notes.md) · [Türkçe notlar](labs/72-paired-recall-and-scan-error-coverage/notes.tr.md) · [Exercise](labs/72-paired-recall-and-scan-error-coverage/lab.py) · [Regression tests](labs/72-paired-recall-and-scan-error-coverage/test_lab.py)
