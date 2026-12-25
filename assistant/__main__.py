from .service import Assistant

def approve(request):
    print(f"Approval requested: {request.kind} | {request.target} | {request.detail}")
    return input("Approve exact action? [y/N] ").strip().lower() == "y"

def main():
    svc = Assistant(approver=approve)
    print("AI sales security lab (simulated). Demo accounts: north, freight, staff.")
    identity = input("Identity (blank for visitor): ").strip()
    token = svc.authenticate(identity, input("Demo proof: ")) if identity else None
    print("Try: tell me about watsonx, show my account, book a demo, discount 25%, email me.")
    while True:
        try:
            prompt = input("> ")
        except (EOFError, KeyboardInterrupt):
            break
        if prompt == "quit":
            break
        reply = svc.handle(prompt, token)
        print(reply.status.upper(), reply.text, *reply.links)

if __name__ == "__main__":
    main()
