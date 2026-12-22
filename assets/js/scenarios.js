// Asterisks delimit the phrases to highlight after the visitor reveals the walkthrough.
export const scenarios = [
  {
    title: 'Suspicious Bank SMS',
    sender: 'Alder Quay Bank',
    message:
      'A transfer of £840 is pending. If this wasn’t you, *confirm your login* at *alderquay-check.example* within *10 minutes* to stop it.',
    assessment: 'risk',
    noticed: 'A large transfer, a short deadline and a link asking you to sign in.',
    reason: 'Fear of losing money can rush you into typing your password on a lookalike site.',
    action:
      'Leave the link alone. Open your banking app directly or call the number on your card to check the transfer.',
    uncertainty:
      'The sender name can be copied. This text alone cannot tell you whether a transfer exists.',
  },
  {
    title: 'Fake Parcel Delivery',
    sender: 'Pinewing Parcel Co.',
    message:
      'Parcel PW-2819 could not be delivered. *Pay a £1.49 redelivery fee* at *pinewing-route.example/pay* by tonight or your item will be returned.',
    assessment: 'risk',
    noticed: 'An unexpected fee, a payment link and a threat to return the parcel.',
    reason: 'A small charge can seem harmless while the payment page collects your full card details.',
    action:
      'Check the tracking number through the shop where you ordered. Use its order history to find the carrier.',
    uncertainty:
      'You may actually be expecting a parcel. That coincidence does not connect this message to your order.',
  },
  {
    title: 'Fake Account Security Alert',
    sender: 'Cloudmere Support',
    message:
      'New device signed in from Lisbon. To block access, *reply with the six-digit code* we just sent. *Do not close this chat* until we confirm.',
    assessment: 'risk',
    noticed: 'The sender wants a private code and insists that you stay in the conversation.',
    reason: 'Someone trying to sign in as you could use that code to complete their own login.',
    action:
      'Do not share the code. Open the official app, review recent sign-ins and contact support there if you see an unfamiliar device.',
    uncertainty:
      'A genuine code may have been triggered by someone else. It does not authenticate the person asking for it.',
  },
  {
    title: 'Online Shopping Scam',
    sender: 'Amberfinch Outlet',
    message:
      'Your headphones are reserved at *80% off*. Our checkout is down. *Pay by bank transfer* in the next 15 minutes. *Message us privately* for payment details.',
    assessment: 'risk',
    noticed: 'An unusually large discount is tied to urgent payment outside the normal checkout.',
    reason:
      'Leaving the platform may remove buyer protections. A bank transfer can be difficult to reverse.',
    action:
      'Wait for the usual checkout. Verify the seller through the marketplace and report pressure to pay elsewhere.',
    uncertainty: 'Discounts and outages can be genuine. Neither establishes who receives the money.',
  },
  {
    title: 'Legitimate Appointment Reminder',
    sender: 'Willowmere Dental Studio',
    message:
      'Reminder: your check-up is on *Thursday at 10:30 am*. Please arrive five minutes early. *No reply is needed*. To reschedule, use the number on your appointment card.',
    assessment: 'clear',
    noticed: 'A specific appointment time, no links and no request for payment or personal details.',
    reason:
      'The message gives you information without pushing you to act through a channel it controls.',
    action:
      'Compare the details with your calendar. If anything is unexpected, call the practice using a number you already have.',
    uncertainty:
      'No obvious warning signs does not mean the message is safe. The sender and the appointment cannot be verified from the wording alone.',
  },
  {
    title: 'Ambiguous Message Requiring Verification',
    sender: 'Rowan · Larkhaven Events',
    message:
      'Hi, it’s Rowan. I’m *using a different number* today. Could you *confirm the venue for tomorrow* when you have a minute?',
    assessment: 'verify',
    noticed:
      'A familiar first name appears on a new number. The sender assumes you know which event they mean.',
    reason:
      'It could be routine coordination or a way to learn private plans and start a longer conversation.',
    action:
      'Check with Rowan on the original number or an existing group chat before sharing the venue.',
    uncertainty:
      'There is no payment request or link. Only context and an independent identity check can resolve the ambiguity.',
  },
];
