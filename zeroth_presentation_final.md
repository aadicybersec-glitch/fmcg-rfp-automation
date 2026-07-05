# Zeroth Review Presentation Slide Deck: FMCG RFP Response Automation

This document contains the complete, slide-by-slide content and verbatim presenter scripts for the **Zeroth Review Presentation**. Each slide is fully detailed so that presenters can read the text and scripts directly.

---

## Slide 1: Title Slide
### **FMCG – RFP Response Automation System**
*An Intelligent Document Intelligence & Retrieval-Augmented Generation (RAG) Platform for Enterprise Procurement Tenders*

* **Course/Context:** Sem-VIII Capstone Project / Engineering Review
* **Development Duration:** 1 Month
* **Team Members & Responsibilities:**
  1. **Member A (UI & Backend Integrations):** Responsible for Next.js/React frontend layout, FastAPI endpoints, and file upload state management.
  2. **Member B (Database & Semantic Matching):** Responsible for Supabase database design, pgvector storage schemas, and document chunking/embeddings.
  3. **Member C (Logic, Business Rules & Exports):** Responsible for prompt engineering (Gemini/OpenAI), human-in-the-loop workflows, and PDF/DOCX exporters.

---
### **Presenter Script (Member A):**
> "Good morning, respected evaluators and professors. Welcome to the Zeroth Review for our capstone project: the FMCG RFP Response Automation System. 
>
> In this project, we are building a secure enterprise proposal engine. Our goal is to solve a multi-billion-dollar operational problem in the Fast-Moving Consumer Goods sector: the slow, repetitive, and error-prone process of responding to retail and distribution tenders. 
>
> My name is Member A, and I will be working on the user interface and API orchestration. My teammates, Member B, will handle the database and vector search, and Member C will build the compliance checking, prompt templates, and file generation components. Today, we will walk you through our problem identification, core architecture, and implementation plan."

---

## Slide 2: Introduction & Domain Context
### **The RFP Challenge in FMCG**
* **The Procurement Landscape:** FMCG companies (such as Nestlé, Unilever, or P&G) operate in hyper-competitive markets. To win high-volume contracts with retail chains (Walmart, Target) or large distributors, they must participate in the RFP (Request for Proposal) process.
* **What is an RFP?** A structured, complex solicitation document issued by buyers, detailing exactly what technical product specifications, logistics capabilities, and compliance standards they require from vendors.
* **The Manual Bottleneck:** High-volume FMCG tenders are issued continuously. Bid teams must read hundreds of pages of requirements, cross-reference them with scattered company folders, and write highly customized, technically accurate responses.
* **The AI-Powered Solution:** By combining natural language processing, vector databases, and Retrieval-Augmented Generation (RAG), we can automate the search and drafting process, creating complete, compliant bid packages in minutes instead of days.

---
### **Presenter Script (Member A):**
> "To understand the context of our project, we must look at how commercial business happens in the FMCG industry. Large supermarket chains or national distributors buy ingredients and products through a formal bidding process called Request for Proposals, or RFPs. 
> 
> When an RFP is released, it is usually a long PDF filled with detailed questions regarding product specifications, warehouse logistics, certification compliance, and quality control. Currently, responding to an RFP is an exhausting manual task. It requires cross-referencing multiple internal catalogs, legal forms, and historic bids. Our system automates this entire pipeline by using an intelligent search engine to instantly retrieve verified company data and construct pre-formatted bid responses."

---

## Slide 3: Real-World Scenario
### **Anatomy of an FMCG Bid Response**
* **The Scenario:** A major retail chain (e.g., Walmart) issues a procurement tender to an FMCG supplier (e.g., Nestlé or Hindustan Unilever).
* **The Retailer's Key Requirements:**
  1. **Company Background:** "Provide your manufacturing capacity and financial stability statements."
  2. **Product Categories:** "Detail your product dimensions, shelf-life, and regulatory certifications (Halal, Kosher, ISO22000)."
  3. **Distribution & Supply Chain:** "Provide counts of distribution centers, retail reach, and lead-delivery times."
  4. **Quality & Compliance:** "Explain your contamination prevention policies and audit logs."
  5. **Sustainability:** "List your plastic reduction target and carbon emission reports."
* **Traditional Handling:** Bid managers copy-paste past answers, edit numbers by hand, and email drafts to department heads for sign-off.
* **Automated Handling:** The system reads the questions, locates the corresponding answers in the database, runs mathematical pricing rules, and displays a completed draft for final sign-off.

---
### **Presenter Script (Member B):**
> "Let's look at a concrete, real-world example of how this operates. Imagine a company like Nestlé or Hindustan Unilever receives a new RFP from a global retailer. The retailer asks for detailed proofs: they want to know the supplier's warehouse counts, quality certificates like Halal or ISO22000, and green initiatives.
> 
> Under the current manual system, employees spend hours digging through previous proposal documents, company documents, and sustainability reports to assemble this information. They face the risk of copy-pasting outdated pricing or incorrect quality standards. Our system solves this by scanning the uploaded RFP, matching the buyer's questions directly to our verified, centralized corporate database, and drafting the responses automatically."

---

## Slide 4: Gaps Identified (Existing Process Gaps)
### **Operational Bottlenecks in the Current Workflow**
* **Fragmented Storage:** Product specifications, pricing rules, and compliance documents are scattered across local desktop folders, emails, and shared network drives.
* **Repetitive Copy-Paste:** Proposal writers copy-paste blocks of text from previous bids, leading to typos, incorrect product specifications, and outdated price quotes.
* **The AI Trust Gap:** Pure generative AI tools (like raw ChatGPT) hallucinate facts, which can lead to legal liability if false product claims are submitted in a binding contract.
* **Approval Delays:** Bids must be reviewed by compliance, sales, and finance managers. Sending drafts back and forth via email delays submissions and leads to lost contract opportunities.

---
### **Presenter Script (Member B):**
> "Through our literature review and market research, we identified several critical gaps in the existing bidding process. First, on the operational side, companies suffer from fragmented storage—information is scattered across different departments. 
> 
> Second, the reliance on manual copy-pasting causes human errors. If a writer accidentally claims a product has an 18-month shelf life when the verified catalog states it only has 12 months, the company faces severe legal liability for breach of contract. 
> 
> Furthermore, current workflows are highly dependent on senior personnel who hold historical bid knowledge in their heads, creating operational bottlenecks when they leave or are unavailable."

---

## Slide 5: Gaps Identified (Technology Gaps)
### **Inadequacies of Current RFP & Software Solutions**
* **Lack of Smart Retrieval (No Semantic Search):** General RFP software uses simple keyword matching (e.g. searching for the word "rice"). If the RFP uses the word "grains" or "cereal," keyword matching fails to retrieve the correct database records.
* **No Automated Compliance Checking:** Existing tools store text templates but cannot programmatically verify numeric constraints (e.g., matching a required lead time of <= 15 days against the catalog's lead time of 10 days).
* **Absence of a Unified Database & API Layer:** Most sales tools do not integrate with production and warehouse databases (ERP systems), causing pricing and stock quantity data to get out of sync.
* **No Built-in Analytical Dashboard:** Sales managers cannot track which types of responses win bids, leaving them without data-driven pricing or matching insights.

---
### **Presenter Script (Member B):**
> "From a technological standpoint, existing RFP tools fall short. First, they rely on basic keyword matching. If an RFP asks about 'distribution reach,' but our internal document files use the phrase 'logistics footprint,' keyword search fails. We need semantic search that understands the meaning behind the words. 
> 
> Second, existing tools do not perform automated compliance validation. They cannot verify numbers, such as checking if our catalog's shelf life meets the client's minimum requirements. 
> 
> Finally, there is a total lack of integration between standard sales templates and real-time database inventories, leading to bids based on out-of-stock items or obsolete pricing."

---

## Slide 6: Problem Statement
### **Formulating the Engineering Challenge**
> "Fast-Moving Consumer Goods (FMCG) companies struggle with highly manual, slow, and error-prone Request for Proposal (RFP) workflows. Existing proposal software lacks semantic search capabilities, failing to match technical specifications and compliance requirements against product catalogs. 
> 
> Furthermore, they do not support deterministic pricing logic and automated compliance checks. This results in delayed bid submissions, high operational costs, pricing inaccuracies, and compliance risks. 
> 
> There is a critical engineering need for an intelligent system that automatically extracts RFP questions, performs semantic matching against verified catalog databases, applies deterministic business rules, and compiles accurate, formatted proposal documents under a secure human-in-the-loop review workflow."

---
### **Presenter Script (Member B):**
> "To sum up these gaps into a formal engineering problem statement: FMCG companies are losing business because their RFP workflows are manual, slow, and prone to errors. 
> 
> Traditional software cannot understand technical specifications, perform semantic searches, or calculate dynamic pricing. 
> 
> Therefore, we need an intelligent, end-to-end system that parses incoming PDF documents, extracts questions, matches them against a verified catalog database using semantic vector matching, applies deterministic pricing rules, and compiles final Word and PDF documents under a strict human-in-the-loop approval dashboard."

---

## Slide 7: Primary & Secondary Project Objectives
### **Measurable Outcomes for Success**

#### **Primary Objectives (The Core Product):**
1. **Automated RFP Parsing:** Automatically extract questions and tables from unstructured PDF files.
2. **Speed Enhancement:** Reduce proposal compilation time from days to under 10 minutes.
3. **Accuracy & Compliance:** Eliminate compliance slip-ups and pricing typos.
4. **Automated Formatting:** Generate formatted, client-ready `.docx` and `.pdf` files.

#### **Secondary Objectives (The Enterprise Ecosystem):**
5. **Centralized Knowledge Base:** Build a single repository for all historic bids and product catalogs.
6. **AI RAG matching:** Implement semantic vector search (`pgvector`) for smart answer retrieval.
7. **Approval Workflows:** Track review statuses (Pending, Approved, Rejected) in the dashboard.
8. **Dynamic Pricing Rules:** Programmatically adjust profit markups, logistics fees, and volume discounts.

---
### **Presenter Script (Member C):**
> "To guide our implementation, we have set clear, measurable objectives, divided into primary and secondary goals. 
> 
> On the primary side, we aim to automate the extraction of questions from uploaded PDFs, reduce proposal compilation times down to minutes, and ensure 100% compliance by outputting pre-formatted Microsoft Word files. 
> 
> Secondarily, we are building a centralized repository for company data, utilizing semantic vector search for smart matching, providing user status controls in the dashboard, and coding deterministic business logic that calculates exact pricing and volume discounts dynamically."

---

## Slide 8: Proposed Technology Stack
### **The Architecture for Scalable Document Intelligence**

* **Frontend Client (Web Dashboard):**
  * **React / Next.js:** For building a fast, interactive, and responsive user dashboard with table editors, upload states, and control sliders.
* **Backend Service (Business Logic API):**
  * **FastAPI (Python):** For high-speed endpoint routing, pdf text processing, database queries, and exporting documents.
* **Database, Storage & Vector Layer:**
  * **Supabase (PostgreSQL):** For structured table management and user authentication.
  * **Supabase Storage:** For storing raw company PDF files and exported bids.
  * **pgvector Extension:** PostgreSQL plugin to store and query high-dimensional text embeddings locally.
* **AI & Document Generation Components:**
  * **OpenAI / Gemini API:** For question extraction and natural language writing.
  * **python-docx & reportlab:** For programmatic Microsoft Word and PDF compilation.

---
### **Presenter Script (Member C):**
> "We selected a modern, enterprise-grade technology stack to ensure scalability and ease of deployment. 
> 
> For our frontend, we are using React and Next.js to create a highly responsive dashboard. 
> 
> Our backend runs on FastAPI, a high-performance Python framework that handles API routing and document processing. 
> 
> For our data layer, we selected Supabase, which provides a production-ready PostgreSQL database, built-in user authentication, and storage. Crucially, we are using the pgvector extension in PostgreSQL, which allows us to perform semantic vector search directly inside the database without needing a separate vector database. 
> 
> Finally, we query OpenAI or Gemini models for extraction and proposal drafting, and compile final documents using python-docx."

---

## Slide 9: System Technical Architecture
### **Data Flow and System Integration Diagram**

```
                      ┌──────────────────────────────────────────────┐
                      │             React / Next.js UI               │
                      └──────────────────────┬───────────────────────┘
                                             │ HTTP Request (JSON)
                                             ▼
                      ┌──────────────────────────────────────────────┐
                      │              FastAPI Backend                 │
                      └──────┬───────────────┬───────────────┬───────┘
                             │               │               │
     File Storage & Auth     │               │ SQL & Vectors │       │ Query & Context
   ┌─────────────────────────▼───┐   ┌───────▼───────────┐   │   ┌───▼───────────────┐
   │       Supabase Storage      │   │ Supabase Database │   └───►   Gemini /        │
   │       (Company PDFs)        │   │ (pgvector Search) │       │   OpenAI API      │
   └─────────────────────────────┘   └───────────────────┘       └───────────────────┘
```

* **The Ingestion Pipeline:** Users upload RFP PDFs. FastAPI extracts text, runs OCR if necessary, and calls the AI API to isolate individual questions.
* **The Retrieval & Match Pipeline:** The question text is embedded and compared against stored document chunks in `pgvector` to pull out matching facts.
* **The Generation & Export Pipeline:** Retrieved facts are passed to the AI to write draft answers. The draft answers are reviewed, edited in the UI, and compiled into styled `.docx` files.

---
### **Presenter Script (Member C):**
> "This slide illustrates our system architecture and data flow. 
> 
> The process begins at the top, where a user uploads an RFP PDF in the Next.js frontend. The file is sent to our FastAPI backend. 
> 
> The backend saves files to Supabase Storage, queries our database using standard SQL and pgvector similarity checks, and calls the Gemini or OpenAI API to extract structured fields. 
> 
> Once matching records and pricing are retrieved, the backend packages them as context for the AI service to write a draft. This draft goes back to the frontend dashboard where the user can review and approve it. 
> 
> Finally, the approved data is compiled into a professional document and returned to the user."

---

## Slide 10: Database Design & pgvector Storage
### **Relational Schema for RFP Workflows**

```
  ┌──────────────┐      ┌───────────────┐      ┌─────────────────┐
  │    users     │      │   documents   │      │ document_chunks │
  ├──────────────┤      ├───────────────┤      ├─────────────────┤
  │ user_id (PK) │◄────┬┤ doc_id (PK)   │◄────┬┤ chunk_id (PK)   │
  │ email        │      ││ file_path     │      ││ doc_id (FK)     │
  │ role         │      ││ uploaded_by   │      ││ content         │
  └──────────────┘      └└──────────────┘      ││ embedding (VEC) │
                                               └└─────────────────┘
  ┌──────────────┐      ┌───────────────┐      ┌─────────────────┐
  │    rfps      │      │   questions   │      │    responses    │
  ├──────────────┤      ├───────────────┤      ├─────────────────┤
  │ rfp_id (PK)  │◄────┬┤ quest_id (PK) │◄────┬┤ resp_id (PK)    │
  │ ref_number   │      ││ rfp_id (FK)   │      ││ quest_id (FK)   │
  │ status       │      ││ text          │      ││ text_draft      │
  └──────────────┘      └└──────────────┘      ││ approved_by     │
                                               └└─────────────────┘
```

* **`users`:** Tracks permissions and roles (Admin, Writer, Approver).
* **`documents` & `document_chunks`:** Stores uploaded company knowledge base files and their corresponding sentence vector embeddings.
* **`rfps` & `questions`:** Stores uploaded tenders, reference numbers, and the individual questions parsed from them.
* **`responses`:** Stores AI-generated draft answers, custom pricing breakdowns, and human approval tracking statuses.

---
### **Presenter Script (Member B):**
> "Let's examine our database design, which resides completely in Supabase. We have structured a clean relational schema to support both structured metadata and vector retrieval. 
> 
> We have six core tables. The 'users' table manages user authentication and roles. 
> 
> The 'documents' table tracks corporate PDFs, and the 'document_chunks' table stores the text segments along with their vector embeddings generated by our embedding models. 
> 
> The 'rfps' table holds tracking data for uploaded tenders, and the 'questions' table holds individual parsed questions. 
> 
> Finally, the 'responses' table saves the draft answers, pricing audits, and the final approval status. This setup allows us to query metadata and vectors in a single database step."

---

## Slide 11: Why Supabase?
### **Strategic Decision to Reduce Architectural Complexity**
* **Unified Data Layer:** PostgreSQL handles both standard relational records (users, history, pricing logs) and high-dimensional vector similarity searches (`pgvector`) in a single database.
* **Built-in Authentication:** Supabase provides secure User Registration and Role-Based Access Control out of the box, reducing backend development overhead.
* **Scalable File Storage:** Supabase Storage offers integrated buckets for corporate documents and final proposal files.
* **Auto-generated REST APIs:** Instantly creates APIs for our tables, reducing boilerplate backend code and speeding up frontend integration.
* **College Project Fit:** Eliminates the operational cost and complexity of spinning up three separate servers (database, vector index, and file host), making the project highly maintainable and easy to host.

---
### **Presenter Script (Member B):**
> "A key architectural question is: Why choose Supabase instead of a separate database and vector store? 
> 
> For our project, using Supabase dramatically reduces system complexity. PostgreSQL serves as our relational store, and with pgvector, it also acts as our vector database. 
> 
> We do not have to manage and sync data between separate platforms. Additionally, Supabase provides built-in user authentication and secure storage for our PDFs. 
> 
> This means we can deploy the entire data layer with a single service, keeping our architecture clean, fast, and easy to maintain within a college project scope."

---

## Slide 12: Actual Implementation Workflow
### **Phase 1: Knowledge Ingestion & Document Processing**

```
[Admin Uploads PDF] ➔ [Extract Text via pdfplumber] ➔ [Chunk Text] ➔ [Generate Embeddings] ➔ [Save to pgvector]
```

* **Step 1: Knowledge Base Creation**
  * Admin uploads verified corporate files (e.g. `Company Profile.pdf`, `Product Catalog.pdf`, `Sustainability Report.pdf`) using the web dashboard.
  * Files are stored in Supabase Storage buckets.
* **Step 2: Document Processing & Vectorization**
  * FastAPI extracts raw text from PDFs using `pdfplumber`.
  * The text is chunked into logical paragraphs of approximately 500 characters.
  * An embedding model converts each chunk into a high-dimensional vector array.
  * The chunk content and vector array are stored in the `document_chunks` database table.

---
### **Presenter Script (Member A):**
> "Let's walk through our step-by-step implementation workflow, starting with Phase 1: Ingestion and Processing. 
> 
> First, an administrator uploads the company's verified documents—such as product catalogs, logistics footprints, and previous RFP responses. 
> 
> These files are saved in Supabase Storage. Second, in the background, our FastAPI server extracts the text using pdfplumber. 
> 
> It splits the text into small, readable chunks and runs them through an embedding model to convert the words into vector coordinates. 
> 
> These coordinates are stored in our pgvector table, creating our semantic search knowledge base."

---

## Slide 13: Actual Implementation Workflow
### **Phase 2: Question Extraction & Semantic Matching**

```
[User Uploads RFP] ➔ [AI Extracts Questions] ➔ [Embed Questions] ➔ [pgvector Query] ➔ [Retrieve Facts]
```

* **Step 3: RFP Ingestion**
  * The sales user uploads the buyer's new RFP PDF (e.g. `Retailer_RFP.pdf`).
  * The file is cataloged under a new ID in the `rfps` table.
* **Step 4: AI-Powered Question Extraction**
  * The system extracts the PDF text and passes it to Gemini/OpenAI with a strict parser prompt to identify and separate individual questions.
  * Questions are saved in the database.
* **Step 5: Semantic Retrieval Search**
  * For each extracted question, the system generates a query vector.
  * It runs a similarity query against the database to fetch the most relevant corporate document chunks.

---
### **Presenter Script (Member A):**
> "Phase 2 covers RFP Upload, Question Extraction, and Search. 
> 
> In Step 3, the sales representative uploads the new RFP PDF. 
> 
> In Step 4, the FastAPI backend parses the text and prompts the AI model to locate and extract each individual question from the document. 
> 
> Once the questions are isolated, Step 5 kicks in: the system takes each question, converts it into a vector, and queries the database. 
> 
> The database calculates the cosine similarity and returns the top matching facts from our corporate knowledge base, matching 'distribution capabilities' with our logistics footprint documents."

---

## Slide 14: Actual Implementation Workflow
### **Phase 3: Response Generation, Human-in-the-Loop, and Export**

```
[Prompt LLM with Facts] ➔ [Draft Answers] ➔ [Human Review & Price Override] ➔ [Compile Word/PDF]
```

* **Step 6: AI Response Generation**
  * The system feeds the retrieved facts and the original question to the LLM.
  * Prompt instructions command the AI to write a professional proposal answer using **only** the provided facts to ensure zero hallucinations.
* **Step 7: Human-in-the-Loop (HITL) Review**
  * The dashboard displays the question, the matched product, the calculated price breakdown, and the drafted response.
  * Sales managers can edit text, swap matched products, and adjust profit margin percentages.
* **Step 8: Document Compilation & Export**
  * The approved proposal table and executive summary are written into formatted `.docx` and `.pdf` files and saved to storage.

---
### **Presenter Script (Member C):**
> "The final phase of our workflow covers generation, review, and export. 
> 
> In Step 6, the system takes the retrieved corporate facts and feeds them to our AI model to write a draft answer. We enforce strict instructions in our prompt to prevent the model from hallucinating or making up details. 
> 
> In Step 7, we introduce our Human-in-the-Loop review screen. The user reviews the draft, adjusts pricing markups, or overrides matches if needed. 
> 
> Finally, in Step 8, once the user approves the bid, our system compiles the commercial data and text tables into a professional, pre-styled Microsoft Word or PDF document, ready for download."

---

## Slide 15: Applications & Key Features
### **Business Utility and System Features**

#### **Key Enterprise Features:**
* **Explainable Matches:** Displays database match scores to build trust.
* **Deterministic Pricing:** Ensures pricing math is calculated by Python, not guessed by AI.
* **Collaborative Workflow:** Tracks approval states (Pending, Approved) across departments.

#### **Target Business Applications:**
* **Distributor Onboarding Tenders:** Speed up submissions to become a preferred regional distributor.
* **Retail Partnerships:** Rapidly reply to supply invitations from major grocery chains.
* **Logistics & Warehousing Tenders:** Streamline contract bids for shipping and transport partners.
* **Internal Knowledge Base:** Serve as an internal search tool for product and technical specifications.

---
### **Presenter Script (Member C):**
> "Our system provides real value to businesses, and we have designed several key features to make it practical for enterprise use. 
> 
> The matches are fully explainable, showing exact database confidence scores. 
> 
> The pricing is completely deterministic, calculating margins, logistics surcharges, and discounts through Python logic. 
> 
> This makes the app highly useful for distributor onboarding, retail partnerships, logistics tenders, and as a centralized internal search engine for product specifications."

---

## Slide 16: Expected Demonstration Flow
### **Zero-Click User Experience Flow**

```
1. Seed Database ➔ 2. Ingest RFP PDF ➔ 3. Review Matches & Edit Prices ➔ 4. Export Proposal
```

* **Step 1: Data Seeding**
  * Showcase the database catalog containing 10 pre-loaded product SKUs (Basmati Rice, Orange Juice, etc.) with certifications and prices.
* **Step 2: Upload and Parsing**
  * Upload a mock RFP document.
  * Display the automatically extracted requirements table.
* **Step 3: Verification & Pricing Adjustments**
  * Trigger compliance checks to show matching catalog SKUs.
  * Use the dashboard slider to adjust profit margins and witness real-time recalculations.
* **Step 4: Proposal Export**
  * Generate and download the finished Microsoft Word proposal file, showing clean formatted tables.

---
### **Presenter Script (Member A):**
> "To demonstrate the system's capabilities, we have planned a four-stage demonstration flow for our final review. 
> 
> We will begin by showing our pre-loaded catalog database in Supabase. 
> 
> Next, we will upload a sample RFP document and show how the system automatically extracts the line items and quantities. 
> 
> We will then trigger the matching engine to show side-by-side compliance audits and adjust the profit margin slider to demonstrate real-time pricing calculations. 
> 
> Finally, we will download the compiled Microsoft Word document to show the professional formatting and table output."

---

## Slide 17: Conclusion
### **Project Roadmap and Expected Business Impact**
* **Summary of Solution:** Automates manual, error-prone RFP tasks using a secure RAG architecture that prevents hallucinations.
* **Technical Feasibility:** Uses standard, robust libraries (`Next.js`, `FastAPI`, `Supabase`, `pgvector`) to ensure high reliability and low setup costs.
* **Expected Impact:**
  * Reduces proposal turnaround times by **95%**.
  * Eliminates technical compliance mismatches and mathematical pricing errors.
  * Lowers operational overhead while increasing overall contract win rates.
* **Immediate Next Steps (Week 1):** Create the Supabase database tables, seed the catalog, and build the FastAPI text extraction parser.

---
### **Presenter Script (Member C):**
> "In conclusion, the FMCG RFP Response Automation System solves a real, expensive problem by combining AI reading capabilities with database-backed checks. 
> 
> Our architecture is technically feasible, modular, and can be built within our 1-month timeline using Next.js, FastAPI, and Supabase. 
> 
> By implementing this platform, we can cut proposal turnaround times by 95% while guaranteeing contract compliance. 
> 
> Our immediate next step for the upcoming week is to establish our Supabase database schema, seed our product catalog, and build our text extraction parser. 
> 
> Thank you, and we are now open for any questions or feedback from the committee."
