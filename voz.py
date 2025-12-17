from pathlib import Path
from openai import OpenAI
from datetime import datetime
import os

client = OpenAI()

# # def texto_a_voz(texto, archivo_salida="audio.mp3"):
#     """
#     Convierte texto a voz natural estilo humano y lo guarda en un archivo MP3.
#     """
#     ruta = Path(archivo_salida)

#     with client.audio.speech.with_streaming_response.create(
#         model="gpt-4o-mini-tts",
#         voice="ash",               # Voces: coral, nova, onyx, alloy...
#         input=texto,
#         instructions=(
#             "speak natural and slowly in English like a male professional consultant. "
#             "Use a calm, professional tone with clear articulation."
#         )
#     ) as respuesta:
#         respuesta.stream_to_file(ruta)

#     print(f"✅ Audio generado correctamente: {ruta.resolve()}")
def texto_a_voz(texto, archivo_salida=None):
    # Autonumérico: audio1.mp3, audio2.mp3, etc.
    n = 2
    while os.path.exists(f"audio{n}.mp3"):
        n += 1

    if archivo_salida is None:
        archivo_salida = f"audio{n}.mp3"

    ruta_salida = Path(archivo_salida)

    print(f"⏳ Generando archivo: {archivo_salida}")

    try:
        with client.audio.speech.with_streaming_response.create(
            model="gpt-4o-mini-tts",
            voice="onyx",
            input=texto,
            instructions="Habla con voz masculina, natural y clara."
        ) as respuesta:
            respuesta.stream_to_file(ruta_salida)

        print(f"✅ Audio generado: {ruta_salida.resolve()}")

    except Exception as e:
        print(f"❌ Error al generar el audio: {e}")

# Ejemplo de uso:
if __name__ == "__main__":
    texto = """
    Slide 1
“Good morning everyone, and thank you for joining today’s kickoff session.This meeting marks an important milestone in our shift toward a more data-driven, customer-centric operating model.
Over the next 30 minutes, we’ll align on the vision, value, scope, roles, risks, and timeline of the Salesforce Maps initiative. My goal is to give you a clear understanding of where we’re going, what we will deliver, and how the project will support your strategic objectives across Sales and Marketing.
We’ll also reinforce how this program connects to operational excellence, revenue growth, and improved decision-making at a territory and customer-engagement level. Let’s get started.”

Slide 2
“Let me start with a high-level overview of why this initiative matters.
Today, territory visibility is fragmented. Sales and Marketing rely on manual processes and external, unapproved mapping tools. This results in slow decisions, duplicated effort, and inconsistent forecasting. With Salesforce Maps, we are centralizing territory visualization, enabling geospatial intelligence across Sales and Marketing.The expected outcomes are:
Centralize and visualize territory management (zip-code level).
Enable data-driven analysis for sales workload and market saturation.
Provide field representatives with route planning capabilities.
Enhance marketing strategy with demographic and campaign performance overlays.
Slide 3
“There are three core business drivers behind this project.
The first is operational efficiency. By eliminating offline tools, we save time, reduce errors, and modernize workflows.
The second is territory clarity. Maps will allow leadership and ASMs to immediately see where we are over-saturated, under-penetrated, or misaligned from a contractor or distributor standpoint.
And third, Marketing performance intelligence. With demographic overlays and lead-performance mapping, campaign planning becomes more targeted, measurable, and agile.
These capabilities directly support improved ROI, better resource allocation, and stronger alignment between Sales and Marketing.”

Slide 4
Before we dive into the details of our implementation roadmap, I'd like to take a moment to introduce the exceptional team that will be driving this project to success.
We’ve assigned a dedicated group of professionals who bring together deep expertise in Salesforce Maps implementation, project management, and your business objectives. This collaborative approach ensures we have the right skills at every stage of the journey.
On the Internal Team side, we have:
Alona, our Project Manager, who will be orchestrating all activities and ensuring we stay on track with our timeline and deliverables. Alona brings years of experience managing complex Salesforce implementations and will be your primary point of contact throughout this engagement.
Mohammad, our Maps Solution Architect, is a seasoned expert in designing scalable Salesforce Maps solutions. Mohammad will be responsible for translating your business requirements into a robust technical architecture that meets both your current needs and future growth plans.
Satya, our Maps Developer, will be handling the hands-on configuration and customization work. Satya's technical expertise ensures that every component is built to the highest standards and thoroughly tested before deployment.
On the Client Team, we're fortunate to have strong representation from your organization:
Shelene, Senior Marketing Manager for the Mid-Atlantic region, brings invaluable insights into your marketing operations and territorial dynamics. With over 4 years of experience working with distributors and driving marketing initiatives across the region, Shelene's perspective will be critical in ensuring our solution aligns with your marketing strategy.
Nick Smith represents your Sales Team and will ensure that the solution we build truly addresses the field challenges your sales representatives face every day.
And Susan Conner, our External Salesforce Consultant, brings independent expertise and best practices from across the Salesforce ecosystem, helping us avoid common pitfalls and implement proven solutions.
This combination of internal expertise and client knowledge creates a powerful partnership. Together, we're confident that we'll deliver a solution that not only meets your requirements but exceeds your expectations.
Let's move forward together.

Slide 5
“This engagement spans six weeks and 40 hours of solutioning and delivery.The key components include:
Salesforce Maps setup and configuration
ZIP-based territory visualization inside Salesforce
A core overlay template that your teams can scale independently after training
Route planning enablement, which supports ASM productivity
Rebate ZIP-file integration to support government and utility incentives
This scope ensures a strong foundation, delivering immediate value while enabling scalability in future phases.”

Let's talk about what we're committing to deliver over the next six weeks. This is a focused, 40-hour engagement designed to get Salesforce Maps up and running efficiently.
Week 1 and 2: Discovery & Planning. We'll conduct a thorough requirements gathering session, analyze your current data landscape, and design the technical architecture that will support your Maps implementation. This foundation is critical.
Week 3 and 4: Core Configuration. This is where we build. We'll set up your territories, create the map layers you need, and integrate everything seamlessly with your existing Salesforce objects—accounts, opportunities, contacts—so your data flows naturally.
Week 5: Route Optimization. We'll implement the automated routing algorithms that will save your field team hours every week. We'll also configure the mobile app so your reps can access everything they need in the field.
Week 6: User Enablement and Launch. We deliver comprehensive training to your teams, provide documentation they can reference, and manage the change process. Then we go live and provide initial support to ensure a smooth transition.
Here's what's important: This scope is realistic and achievable. We've built in the time needed to do this right, but we've also kept it focused. If you have additional needs beyond these five phases, we can absolutely discuss them—but they would be separate conversations with separate timelines and budgets.
Any questions about what we're covering?


Slide 6
“To maintain precision and deliver within timeframe, several items are intentionally out of scope.These include a full rebuild of Salesforce Territory Management, custom dashboards, and advanced multi-layer demographic modeling.
These capabilities can be explored as potential Phase 2 items once the foundation is established.”


Now, before we move forward, it's important that we're all aligned on what falls outside the boundaries of this engagement. Clear expectations around scope are critical to project success, and I want to be transparent about what we're not covering in this initial implementation.
First, Advanced Customization. While Salesforce Maps is highly configurable, any custom development work beyond standard configuration—such as complex Apex code or specialized Lightning Web Components—falls outside this scope. These types of customizations require additional time and specialized resources, and we can certainly discuss them as a separate engagement if needed.
Second, Third-Party Integrations. Our implementation focuses on Salesforce's native capabilities. If you need to integrate Salesforce Maps with external mapping services, specialized route planning tools, or geographic data providers beyond what Salesforce natively offers, that would require a separate evaluation and additional budget.
Third, Historical Data Migration. While we'll ensure your current data is clean and ready for Maps, extensive data cleansing or migration of legacy territory assignments and historical routing information is not included. We recommend working with your data team to prepare this information beforehand, and we're happy to provide guidance on best practices.
And finally, Enterprise Features. Advanced analytics dashboards, Einstein AI territory recommendations, or complex multi-layer territory hierarchies that require additional licensing are not part of this scope. These are powerful capabilities that we can certainly explore in future phases.
Here's the important takeaway: Any requirements beyond what we've outlined will be evaluated separately and may require additional time and budget allocation. This isn't about limitations—it's about being realistic and ensuring we deliver excellence on what we commit to.
If you have questions about whether something falls within or outside of scope, please don't hesitate to ask. That's exactly what we're here for.


Slide 7
“From the Sales perspective, the requirements focus on actionable visibility and efficiency.Salesforce Maps will support ZIP-level views of contractor and distributor relationships, enable ASM workload balancing, and streamline route planning for daily operations.
This allows Sales leadership to optimize coverage, reduce travel inefficiencies, and proactively identify market gaps.”

Slide 8
“Marketing gains a powerful visualization layer enabling true geospatial intelligence.They will be able to run saturation reports, overlay demographic data, and visually assess the performance of lead-driven campaigns.
Importantly, this sets the groundwork for a future Data Cloud → Marketing Cloud connection, automating campaign audience generation.”

Slide 9
“Here is the technical architecture we are enabling.
Today, your ecosystem includes Salesforce, Marketing Cloud, and a custom ZIP-based logic layer. Sales uses external tools for mapping, which creates fragmentation.
In the future state, we unify all mapping, planning, and segmentation into Salesforce Maps.We introduce Data Cloud as the long-term bridge between Salesforce and Marketing Cloud.
This architecture eliminates tool fragmentation and provides a scalable backbone for future analytics and campaign automation.”

Slide 10

“We’ve identified key risks and defined mitigation strategies upfront.Limited hours → we prioritize MVP and defer non-essential items.Data quality → we validate early to prevent rework.Dependencies → we manage them via weekly cross-functional syncs.
This proactive approach ensures we stay within scope, timeline, and quality expectations.”

Slide 11
“Here is our six-week delivery timeline.
Week 1–2 focus on discovery, data validation, and establishing the territory visualization structure.Weeks 3–4 cover overlay creation, saturation insights, and routing enablement.Week 5 focuses on marketing overlays and demography mapping.Week 6 concludes with UAT, training, and the go/no-go checkpoint.

Slide 12
Time to ask
Before we wrap up, I want to make sure we've addressed all your concerns and answered any questions you might have. This is your opportunity to dive deeper into any aspect of the project
Slide 13
We appreciate your time and attention today. We are confident that Salesforce Maps can empower your teams and drive significant value for your organization.


    """
    texto_a_voz(texto)