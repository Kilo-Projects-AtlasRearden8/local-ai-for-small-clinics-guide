Problem: Small clinic administrative staff (receptionists, nurses) at 10-50 physician practices must draft scheduling letters and clinical note templates daily but cannot use public AI (ChatGPT/Claude) because entering any patient demographics, diagnoses, or treatment details violates HIPAA, exposing the clinic to $50k+ fines per incident. A receptionist at a 3-physician clinic in Indiana recently received a warning from her state board after accidentally pasting a patient's name and visit reason into a public ChatGPT prompt to draft a follow-up letter.

Who: Front-desk administrative staff at small clinics who manage patient scheduling, referral letters, and visit summaries. They typically have minimal IT support, zero AI/prompt engineering training, and budgets too small for enterprise AI subscriptions with business associate agreements (BAA).

Today: These staff cope in three ways: (1) typing letters from memory using static Word templates — takes 2-3 hours per week per staff member, produces inconsistent output, and still risks errors from memory lapses; (2) using public AI and risking HIPAA violations because no local option exists; (3) paying $200+/month per user for enterprise AI with BAA, which most small clinics simply cannot afford. All three approaches hurt staff burnout and patient experience.

Alternatives: 
1. "ChatGPT Enterprise with BAA" — still sends data to OpenAI servers; requires internet connection; $30/user/month minimum, out of reach for small clinics; no true data privacy since prompts are processed externally.
2. "Manual Word template typing" — time-consuming (2-3 hours/week per staff), no AI assistance, inconsistent formatting, relies on human memory which risks errors and omissions in patient communication.

Why this wins: Runs entirely offline with Ollama and local LLMs (Llama 3.2, Mistral, etc.), zero patient data ever leaves the clinic network, deployable on a $50 Raspberry Pi or existing clinic server, free open-source models eliminate subscription costs, full HIPAA compliance by design since all processing stays on-premises, customizable prompt templates for scheduling letters, note templates, and office tasks, and staff can be trained in 30 minutes with no AI expertise required.

VERDICT: BUILD