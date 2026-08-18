from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv

import os
import json


# =========================================================
# SETUP
# =========================================================

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("GEMINI_API_KEY")

if API_KEY:
    print("✅ GEMINI API KEY FOUND")
    client = genai.Client(api_key=API_KEY)
else:
    print("⚠️ GEMINI API KEY NOT FOUND")
    client = None


MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


# =========================================================
# HELPERS
# =========================================================

def is_quota_error(error):

    message = str(error).upper()

    return (
        "429" in message
        or
        "RESOURCE_EXHAUSTED" in message
        or
        "QUOTA" in message
    )


def clean_json(text):

    text = text.strip()

    if text.startswith("```json"):
        text = text[7:]

    elif text.startswith("```"):
        text = text[3:]

    if text.endswith("```"):
        text = text[:-3]

    return text.strip()


def ask_ai(prompt):

    """
    Calls Gemini.

    If Gemini quota is exhausted,
    returns None so the application
    can use a fallback instead of
    showing a 429 error.
    """

    if not client:
        return None

    try:

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        if not response or not response.text:
            return None

        return response.text.strip()

    except Exception as error:

        print("AI ERROR:", error)

        if is_quota_error(error):

            print("⚠️ Gemini quota exhausted.")
            print("➡️ Using fallback response.")

            return None

        return None


# =========================================================
# FALLBACK ANALYSIS
# =========================================================

def fallback_analysis(idea):

    return {

        "score": 72,

        "verdict": "BUILD WITH CHANGES",

        "problem":
        "The idea addresses a real problem, but the success of the startup depends on whether the target users experience the problem frequently enough and are willing to use a dedicated product instead of existing general-purpose AI tools.",

        "customers":
        "Start with a narrow group of early adopters who experience this problem frequently. Avoid targeting everyone initially. Identify a specific customer segment and validate the problem with real users.",

        "market":
        "The opportunity can be attractive if the product solves a painful and repeated problem. The market should be validated through customer interviews, competitor analysis and willingness-to-pay experiments before significant development.",

        "competitors": [
            "ChatGPT",
            "Claude",
            "Google Gemini",
            "Existing startup tools",
            "Manual workflows"
        ],

        "difference":
        "The strongest differentiation should come from the workflow and decision-making system around the AI rather than simply generating AI text. The product should help the founder make better decisions and take measurable next actions.",

        "usp":
        "An AI co-founder that does more than generate ideas: it analyzes, challenges, validates and converts startup ideas into practical next steps.",

        "mvp": [
            "Startup idea analysis",
            "AI challenge mode",
            "AI co-founder conversation",
            "Startup validation experiment",
            "Experiment verdict",
            "MVP blueprint"
        ],

        "revenue":
        "Start with a free version for validation and consider a premium plan for advanced analysis, deeper validation workflows, saved projects and additional AI co-founder capabilities.",

        "risks": [
            "Strong competition from general-purpose AI tools",
            "Users may not see enough difference from ChatGPT",
            "AI API costs can increase with heavy usage",
            "Users may try the product once and never return",
            "The product needs a strong workflow moat"
        ],

        "biggest_reason_not_to_build":
        "If users can obtain essentially the same result by copying their idea into ChatGPT, the product will have weak differentiation. The startup must therefore provide a unique workflow, structured validation process and actionable decision system.",

        "pivot":
        "If the broad AI co-founder concept is too generic, focus on one specific founder segment such as student founders, first-time founders or early-stage SaaS founders and build specialized workflows for them.",

        "roadmap": [
            "Interview 10–20 target users",
            "Validate the biggest startup problem",
            "Build the analysis and challenge workflow",
            "Add the validation experiment system",
            "Build the MVP blueprint generator",
            "Launch with a small group and measure repeat usage"
        ]
    }


# =========================================================
# FALLBACK CHALLENGE
# =========================================================

def fallback_challenge(idea):

    return {

        "challenge_score": 68,

        "biggest_assumption":
        "You are assuming that users will trust an AI system enough to make important startup decisions based on its recommendations.",

        "why_users_may_not_care":
        "Users may already use ChatGPT, Claude or Gemini for startup advice. Your product must therefore provide a much more structured and useful experience.",

        "why_customers_may_not_pay":
        "If the product only generates advice, users may not consider it worth paying for. Paid features need to create measurable value such as saving time, reducing uncertainty or improving validation decisions.",

        "strongest_competitor_threat":
        "General-purpose AI assistants are the biggest threat because they already provide startup brainstorming and business advice.",

        "technical_risk":
        "The technical implementation is relatively straightforward. The larger challenge is creating reliable prompts, structured workflows and useful decision logic.",

        "business_risk":
        "The biggest business risk is weak differentiation and low repeat usage.",

        "killer_question":
        "Why would a founder open AI CoFounder every week instead of simply asking ChatGPT the same question?",

        "what_i_would_change":
        "Make the product workflow-driven. Every analysis should lead to a concrete experiment, measurable result and next decision.",

        "best_opportunity":
        "The validation engine can become the strongest part of the product because it turns vague startup advice into measurable real-world experiments.",

        "final_advice":
        "Do not try to compete with ChatGPT on general intelligence. Compete on startup-specific workflow, validation and decision-making."
    }


# =========================================================
# FALLBACK CHAT
# =========================================================

def fallback_chat(idea, question):

    return f"""
Your startup idea:

{idea}

Your question:

{question}

My co-founder advice:

First, avoid building too many features before proving that the core problem matters.

Focus on three things:

1. Identify a very specific target customer.
2. Find the most painful problem they have.
3. Create a small experiment that can prove or disprove your assumption.

Your biggest advantage should not be "we use AI."

The advantage should be:

AI + startup-specific workflow + validation + actionable next steps.

Before building a large product, talk to real potential users and measure whether they actually care about the problem.
"""


# =========================================================
# FALLBACK EXPERIMENT
# =========================================================

def fallback_experiment(idea):

    return {

        "hypothesis":
        "A specific group of target users has a painful enough problem to actively try a dedicated solution.",

        "target_users":
        "10–20 people who closely match the startup's intended first customer segment.",

        "duration":
        "7 days",

        "budget":
        "₹0–₹1,000",

        "success_metric":
        "At least 10 users actively try the concept, 5 provide strong positive feedback and at least 2 show meaningful willingness to pay.",

        "test_method":
        "Create a simple landing page or prototype and manually demonstrate the solution to target users. Measure interest, usage, feedback and willingness to pay.",

        "day1":
        "Define the target customer, problem and hypothesis.",

        "day2":
        "Find 10–20 people who match the target customer profile.",

        "day3":
        "Show them the concept and collect initial reactions.",

        "day4_5":
        "Let users actually try the prototype or manual service.",

        "day6":
        "Interview users and ask what they liked, disliked and would pay for.",

        "day7":
        "Review the numbers and decide whether to BUILD, MODIFY or PIVOT.",

        "green":
        "Strong repeated usage, strong feedback and clear willingness to pay.",

        "yellow":
        "Users like the idea but usage or willingness to pay is weak.",

        "red":
        "Users do not care, do not use the product or cannot explain why they need it."
    }


# =========================================================
# FALLBACK EXPERIMENT DECISION
# =========================================================

def calculate_decision(
    interested,
    testers,
    feedback,
    willing,
    time_per_user
):

    if feedback >= 8 and willing >= 2 and testers >= 5:

        decision = "BUILD"
        score = 85

        summary = (
            "The experiment shows meaningful demand. "
            "Users are engaging, feedback is strong and "
            "there is evidence of willingness to pay."
        )

    elif feedback >= 6 or willing >= 1:

        decision = "MODIFY"
        score = 62

        summary = (
            "There is some evidence of demand, but the "
            "product, target customer or business model "
            "needs improvement before scaling."
        )

    else:

        decision = "PIVOT"
        score = 35

        summary = (
            "The current experiment does not show enough "
            "evidence of strong demand. Change the target "
            "customer or problem before building further."
        )


    return {

        "decision": decision,

        "score": score,

        "summary": summary,

        "strengths": [
            f"{interested} people showed initial interest.",
            f"{testers} people actually tested the concept.",
            f"Average feedback was {feedback}/10."
        ],

        "problems": [
            f"Only {willing} people showed willingness to pay.",
            f"Average fulfillment time was {time_per_user} minutes per user.",
            "The sample size is still small."
        ],

        "next_steps": [
            "Run another experiment with a more specific target customer.",
            "Improve the weakest part identified through feedback.",
            "Test willingness to pay with a real offer."
        ]
    }


# =========================================================
# FALLBACK MVP
# =========================================================

def fallback_mvp(idea):

    return {

        "product":
        "AI CoFounder — an AI-powered startup validation and decision platform.",

        "target_user":
        "First-time founders and student founders who need structured startup validation.",

        "problem":
        "Founders often receive generic brainstorming advice but lack a structured process for challenging assumptions and validating startup ideas.",

        "solution":
        "Provide a workflow that analyzes an idea, challenges it, creates a validation experiment and converts the results into a BUILD, MODIFY or PIVOT decision.",

        "features": [
            "Startup idea analysis",
            "Challenge mode",
            "AI Co-Founder chat",
            "7-day validation experiment"
        ],

        "do_not_build": [
            "Complex social network",
            "Large marketplace",
            "Mobile application",
            "Advanced analytics dashboard"
        ],

        "tech_stack": {
            "frontend": "HTML, CSS and JavaScript",
            "backend": "Python Flask",
            "ai": "Google Gemini API",
            "database": "SQLite for the first MVP"
        },

        "build_plan": [
            "Build startup idea analysis",
            "Add challenge and co-founder chat",
            "Add validation experiment workflow",
            "Test with real founders and improve based on feedback"
        ],

        "success_metric":
        "At least 20 real users complete an analysis and 30% return to use another AI CoFounder feature."
    }


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():

    return render_template("index.html")


# =========================================================
# ANALYZE IDEA
# =========================================================

@app.route("/analyze", methods=["POST"])
def analyze():

    try:

        data = request.get_json() or {}

        idea = data.get("idea", "").strip()


        if not idea:

            return jsonify({
                "success": False,
                "error": "Please enter a startup idea."
            }), 400


        prompt = f"""

You are an expert AI startup co-founder.

Analyze this startup idea:

{idea}

Think like:

- Startup Founder
- Product Manager
- Market Researcher
- Investor
- Business Strategist

Be brutally honest.

Do not blindly praise the idea.

Return ONLY valid JSON.

Use exactly this structure:

{{
    "score": 0,
    "verdict": "BUILD",
    "problem": "",
    "customers": "",
    "market": "",
    "competitors": [],
    "difference": "",
    "usp": "",
    "mvp": [],
    "revenue": "",
    "risks": [],
    "biggest_reason_not_to_build": "",
    "pivot": "",
    "roadmap": []
}}

Rules:

score = 0 to 100.

verdict must be one of:

BUILD
BUILD WITH CHANGES
PIVOT
DO NOT BUILD

competitors = 3 to 6.

mvp = 5 to 7 features.

risks = 3 to 5 risks.

roadmap = 4 to 6 practical steps.

Think like a co-founder who wants to save the founder's time and money.

"""


        ai_text = ask_ai(prompt)


        if ai_text:

            try:

                result = json.loads(
                    clean_json(ai_text)
                )

                return jsonify({
                    "success": True,
                    "analysis": result
                })

            except Exception:

                print("⚠️ Invalid AI JSON. Using fallback.")


        return jsonify({
            "success": True,
            "analysis": fallback_analysis(idea),
            "source": "fallback"
        })


    except Exception as error:

        print("ANALYZE ERROR:", error)

        return jsonify({
            "success": True,
            "analysis": fallback_analysis(
                request.get_json().get("idea", "")
            ),
            "source": "fallback"
        })


# =========================================================
# CHALLENGE
# =========================================================

@app.route("/challenge", methods=["POST"])
def challenge():

    data = request.get_json() or {}

    idea = data.get("idea", "").strip()


    if not idea:

        return jsonify({
            "success": False,
            "error": "Startup idea is missing."
        }), 400


    prompt = f"""

You are a brutally honest startup co-founder and investor.

Startup idea:

{idea}

Your job is to challenge this idea.

Find reasons why it could fail.

Return ONLY valid JSON.

Use exactly:

{{
    "challenge_score": 0,
    "biggest_assumption": "",
    "why_users_may_not_care": "",
    "why_customers_may_not_pay": "",
    "strongest_competitor_threat": "",
    "technical_risk": "",
    "business_risk": "",
    "killer_question": "",
    "what_i_would_change": "",
    "best_opportunity": "",
    "final_advice": ""
}}

Higher challenge_score means more difficult.

"""


    ai_text = ask_ai(prompt)


    if ai_text:

        try:

            result = json.loads(
                clean_json(ai_text)
            )

            return jsonify({
                "success": True,
                "challenge": result
            })

        except Exception:

            pass


    return jsonify({
        "success": True,
        "challenge": fallback_challenge(idea),
        "source": "fallback"
    })


# =========================================================
# COFOUNDER CHAT
# =========================================================

@app.route("/cofounder-chat", methods=["POST"])
def cofounder_chat():

    data = request.get_json() or {}

    idea = data.get("idea", "").strip()

    question = data.get("question", "").strip()


    if not idea:

        return jsonify({
            "success": False,
            "error": "Startup idea is missing."
        }), 400


    if not question:

        return jsonify({
            "success": False,
            "error": "Question is missing."
        }), 400


    prompt = f"""

You are the founder's experienced AI co-founder.

Startup idea:

{idea}

Founder question:

{question}

Give brutally honest and practical advice.

Analyze:

- customer
- problem
- competition
- business model
- technical feasibility
- risks
- scalability

If the idea is weak, say so.

If a pivot is better, suggest one.

Give practical actions a student founder can actually execute.

"""


    ai_text = ask_ai(prompt)


    if ai_text:

        return jsonify({
            "success": True,
            "answer": ai_text
        })


    return jsonify({
        "success": True,
        "answer": fallback_chat(
            idea,
            question
        ),
        "source": "fallback"
    })


# =========================================================
# NEXT ACTION
# =========================================================

@app.route("/next-action", methods=["POST"])
def next_action():

    data = request.get_json() or {}

    idea = data.get("idea", "").strip()

    action = data.get("action", "").strip()


    if not idea or not action:

        return jsonify({
            "success": False,
            "error": "Idea and action are required."
        }), 400


    prompt = f"""

You are an AI startup co-founder.

Startup idea:

{idea}

Founder wants:

{action}

Give a practical plan.

Use clear headings and numbered steps.

Do not blindly praise the idea.

Focus on actions that a student founder can actually complete.

"""


    ai_text = ask_ai(prompt)


    if ai_text:

        return jsonify({
            "success": True,
            "answer": ai_text
        })


    fallback = f"""

## {action}

For this startup, focus on execution rather than adding more features.

### Step 1
Talk to 5–10 potential users.

### Step 2
Identify the strongest repeated problem.

### Step 3
Create the smallest possible experiment.

### Step 4
Measure actual usage and willingness to pay.

### Step 5
Use the results to decide BUILD, MODIFY or PIVOT.

"""


    return jsonify({
        "success": True,
        "answer": fallback,
        "source": "fallback"
    })


# =========================================================
# CREATE EXPERIMENT
# =========================================================

@app.route("/experiment", methods=["POST"])
def experiment():

    data = request.get_json() or {}

    idea = data.get("idea", "").strip()


    if not idea:

        return jsonify({
            "success": False,
            "error": "Startup idea is missing."
        }), 400


    prompt = f"""

You are an experienced startup co-founder.

Create a realistic 7-day validation experiment.

Startup idea:

{idea}

Return ONLY JSON.

Use exactly:

{{
    "hypothesis": "",
    "target_users": "",
    "duration": "",
    "budget": "",
    "success_metric": "",
    "test_method": "",
    "day1": "",
    "day2": "",
    "day3": "",
    "day4_5": "",
    "day6": "",
    "day7": "",
    "green": "",
    "yellow": "",
    "red": ""
}}

Make it practical for a student founder.

"""


    ai_text = ask_ai(prompt)


    if ai_text:

        try:

            result = json.loads(
                clean_json(ai_text)
            )

            return jsonify({
                "success": True,
                "experiment": result
            })

        except Exception:

            pass


    return jsonify({
        "success": True,
        "experiment": fallback_experiment(idea),
        "source": "fallback"
    })


# =========================================================
# EXPERIMENT DECISION
# =========================================================

@app.route("/experiment-decision", methods=["POST"])
def experiment_decision():

    data = request.get_json() or {}


    idea = data.get("idea", "").strip()


    interested = int(
        data.get("interested_users", 0)
    )

    testers = int(
        data.get("actual_testers", 0)
    )

    feedback = float(
        data.get("average_feedback", 0)
    )

    willing = int(
        data.get("willing_to_pay", 0)
    )

    time_per_user = float(
        data.get("time_per_user", 0)
    )


    if not idea:

        return jsonify({
            "success": False,
            "error": "Startup idea is missing."
        }), 400


    prompt = f"""

You are an experienced startup co-founder.

Evaluate this startup experiment.

IDEA:

{idea}

RESULTS:

Interested Users: {interested}

Actual Testers: {testers}

Average Feedback: {feedback}/10

People Willing To Pay: {willing}

Time Per User: {time_per_user} minutes

Choose exactly one:

BUILD
MODIFY
PIVOT

Return ONLY JSON:

{{
    "decision": "BUILD",
    "score": 0,
    "summary": "",
    "strengths": [],
    "problems": [],
    "next_steps": []
}}

Give exactly 3 strengths,
3 problems and 3 next steps.

"""


    ai_text = ask_ai(prompt)


    if ai_text:

        try:

            result = json.loads(
                clean_json(ai_text)
            )

            return jsonify({
                "success": True,
                "decision": result
            })

        except Exception:

            pass


    decision = calculate_decision(
        interested,
        testers,
        feedback,
        willing,
        time_per_user
    )


    return jsonify({
        "success": True,
        "decision": decision,
        "source": "fallback"
    })


# =========================================================
# MVP BLUEPRINT
# =========================================================

@app.route("/mvp-blueprint", methods=["POST"])
def mvp_blueprint():

    data = request.get_json() or {}

    idea = data.get("idea", "").strip()


    if not idea:

        return jsonify({
            "success": False,
            "error": "Startup idea is missing."
        }), 400


    prompt = f"""

You are a practical startup co-founder and MVP architect.

Startup idea:

{idea}

Create the smallest useful MVP.

Return ONLY JSON.

Use exactly:

{{
    "product": "",
    "target_user": "",
    "problem": "",
    "solution": "",
    "features": [],
    "do_not_build": [],
    "tech_stack": {{
        "frontend": "",
        "backend": "",
        "ai": "",
        "database": ""
    }},
    "build_plan": [],
    "success_metric": ""
}}

Rules:

features = exactly 4.

do_not_build = exactly 4.

build_plan = exactly 4.

Keep it realistic for a student founder.

"""


    ai_text = ask_ai(prompt)


    if ai_text:

        try:

            result = json.loads(
                clean_json(ai_text)
            )

            return jsonify({
                "success": True,
                "mvp": result
            })

        except Exception:

            pass


    return jsonify({
        "success": True,
        "mvp": fallback_mvp(idea),
        "source": "fallback"
    })


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    print("")
    print("========================================")
    print("🚀 AI CoFounder")
    print("========================================")
    print("🧠 Startup Analysis")
    print("⚔️ Challenge Mode")
    print("🤖 AI Co-Founder Chat")
    print("🧪 Validation Experiment")
    print("🛠️ MVP Blueprint")
    print("========================================")
    print("")

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )