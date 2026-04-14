from services.data import get_debtors
from agents.intelligence import decide_call_strategy
from agents.script_generator import generate_script
from services.voice import generate_voice
from agents.learning import log_call, analyze_logs

def run_manager():
    debtors = get_debtors()
    stats = analyze_logs()

    print(f"📊 Success rate: {stats['success_rate']:.2f}\n")

    for d in debtors:
        decision = decide_call_strategy(d)

        print(f"\n🧠 Decision for {d['name']}: {decision}")

        if decision["call_now"]:
            script = generate_script(d, decision["tone"])

            filename = f"outputs/{d['name']}.mp3"
            generate_voice(script, filename)

            log_call({
                "name": d["name"],
                "status": "SUCCESS",
                "tone": decision["tone"]
            })

            print(f"📞 Call generated → {filename}")

        else:
            log_call({
                "name": d["name"],
                "status": "SKIPPED"
            })

            print("⏳ Skipped")