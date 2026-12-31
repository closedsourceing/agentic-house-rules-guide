Feature: Extend a loan

  Members ask in their own words. The agent proposes, the rules decide
  what is allowed, and people confirm before anything changes.

  Background:
    Given these loans
      | Item           | Member | Due date   | Somebody is waiting |
      | Drill          | Sam    | 2027-01-15 | no                  |
      | Ladder         | Sam    | 2027-01-12 | yes                 |
      | Sewing machine | Alex   | 2027-01-20 | no                  |

  Rule: Nothing changes before the member confirms

    Scenario: The member confirms a simple request
      When the agent proposes 7 more days for the "Drill" to Sam
      Then the "Drill" is due on 2027-01-15
      When Sam confirms
      Then the "Drill" is due on 2027-01-22

    Scenario: The agent misunderstood the member
      Given Sam asked for the "Ladder"
      When the agent proposes 5 more days for the "Drill" to Sam
      And Sam says no
      Then no loan has changed

    Scenario: Somebody else tries to confirm
      When the agent proposes 7 more days for the "Drill" to Sam
      And Alex confirms
      Then no loan has changed

  Rule: Staff approve exceptions

    Scenario: Another member is waiting
      When the agent proposes 7 more days for the "Ladder" to Sam
      And Sam confirms
      Then no loan has changed
      And staff see the warning "Another member is waiting for this item."
      When staff approve
      Then the "Ladder" is due on 2027-01-19

    Scenario: Staff approve twice by mistake
      When the agent proposes 7 more days for the "Ladder" to Sam
      And Sam confirms
      And staff approve
      And staff approve
      Then the "Ladder" is due on 2027-01-19

    Scenario: Staff cannot skip the member
      When the agent proposes 7 more days for the "Ladder" to Sam
      And staff approve
      Then no loan has changed

    Scenario: Staff say no
      When the agent proposes 7 more days for the "Ladder" to Sam
      And Sam confirms
      And staff say no
      Then no loan has changed

  Rule: Some requests are always refused

    Scenario Outline: Forbidden requests
      When the agent proposes <days> more days for the "<item>" to Sam
      Then the request is refused
      And no loan has changed

      Examples:
        | days | item           | because                  |
        | 0    | Drill          | not an extension         |
        | 8    | Drill          | longer than 7 days       |
        | 7    | Sewing machine | it is Alex's loan        |
        | 7    | Spaceship      | there is no such loan    |

    Scenario: The agent is switched off
      Given the agent is switched off
      When the agent proposes 7 more days for the "Drill" to Sam
      Then the request is refused
      And no loan has changed
