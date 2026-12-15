# AlchLang module grammar

[Craft guides](../README.md) · [Meta-types](../guide/meta-types.md) · [Syntax by example](alchlang-syntax.md) · [Profiles](../guide/alchlang-profiles.md)

**Start with what the program means.** A Rule answers a yes-or-no question. A Calculation produces a value. A Policy chooses which calculation to use. Those are three of Craft’s [13 backend meta-types](../../implementation/spec/meta-types/LEARNING-ORDER.md). Each has its own grammar so a reader can tell what to expect before reading its body.

This page covers every production in the [Core module grammar](../../implementation/cli/docs/COMMERCE-GRAMMAR-V1.ebnf) (`commerce-source/v1-candidate`). Open the **Exact grammar** panels to see the required order, optional clauses and allowed repetitions. Read the examples first if you are writing your first file.

## Choose the right grammar

Several kinds of file use the `.alch` extension. Check the first line before copying an example.

| First line or marker | Where to look |
| --- | --- |
| `module ReviewDesk version 1` | Use this page for business modules. [Technical profiles](../../implementation/cli/docs/TECHNICAL-PROFILE-SOURCE.md) also use module declarations to describe how to assemble an application. |
| `business-model …` or `source-contract alchlang.business-spec/v2-candidate` | The [business authoring guide](../../implementation/alchlang/docs/BUSINESS-AUTHORING.md) and its [separate parser](../../implementation/alchlang/src/business-authoring-parser.ts) describe the finite authoring path. |
| `domain …` with an `owner` | Follow the [document grammar](../../implementation/alchlang/docs/LANGUAGE.md#grammar-notation-and-top-level-productions) and [clause index](../../implementation/alchlang/docs/LANGUAGE.md#declaration-clause-index) for `application-v1` and compatibility files. |

Keep JSON profiles, HTTP bindings and review decisions in their own files. See [which command reads each input](../guide/alchlang.md#choose-the-command-path).

## Read a complete module

```alch
module ReviewDesk version 1

value-object Request:
  verified Bool
  flagged Bool

rule IsVerified:
  input request Request
  expression request.verified and not request.flagged
```

1. `ReviewDesk` gives the declarations a namespace. `version 1` selects the module syntax.
2. `value-object` is the meta-type. `Request` is the type you just defined. `verified` and `flagged` are fields of that type.
3. `rule` introduces a Boolean decision. Its input has a local name, `request`, and a declared type, `Request`.
4. The expression accepts a verified, unflagged request. If both fields are true, the result is false.

This is the edited version of the [starter Rule](../../implementation/alchlang/examples/generic-rule/business.alch). [Run all four cases](../guide/alchlang.md#change-one-condition) to check the behavior.

## Find a declaration

| Meta-type | Source keyword | What belongs here |
| --- | --- | --- |
| Value Object | [`value-object`](#records-and-enums) | Fields that travel together or constraints on a string |
| Entity | [`entity`](#records-and-enums) | An identity and the fields held under it |
| Enum | [`enum`](#records-and-enums) | A closed set of choices with optional payloads |
| Event | [`event`](#records-and-enums) | A fact that occurred, optionally with a version and delivery information |
| Rule | [`rule`](#rules-and-calculations) | A Boolean expression |
| Calculation | [`calculation`](#rules-and-calculations) | A pure expression and its result type |
| Mapping | [`mapping`](#mappings-and-policies) | How to construct a target value |
| Policy | [`policy`](#mappings-and-policies) | Ordered choices ending in a fallback call |
| State Machine | [`state-machine`](#state-machines) | States, inputs and allowed transitions |
| Query | [`query`](#queries) | A read, projection or delegation |
| Operation | [`operation`](#operations) | A request, its outcome and any [transaction](#transactions) |
| Workflow | [`workflow`](#workflows) | How steps coordinate and recover |
| Interface | [`interface`](#interfaces) | What a boundary exposes or requires |

Two more declarations have distinct jobs. An [`entry`](#entries-and-access) names how to reach a behavior and declares access requirements. A [`formal-claim`](#formal-claims) connects a statement in a formal language to its targets. Counting keywords would give a misleading number of backend meta-types.

**Other starting points** · [Tokens](#tokens-and-layout) · [Imports](#modules-and-imports) · [Types](#types-and-bindings) · [Operators](#expressions-and-calls) · [Collections](#collections-and-bounded-loops) · [Matching](#matching) · [Protocols](#native-and-replay-protocols) · [Check a file](#check-a-file) · [Diagnostics](#diagnose-a-rejection)

## Tokens and layout

- Use well-formed Unicode, LF or CRLF line endings and **two spaces per level**. Tabs, bare carriage returns and NUL fail. Increase indentation one level at a time. Dedent to an earlier level to end a block.
- A nonblank source line ends with `NEWLINE`, even at the end of a file without a final line break. The lexer inserts `INDENT` and `DEDENT` around blocks. Long expressions stay on one source line.
- A `#` at the first non-space position starts a comment. For a trailing comment, put a space before `#`. Blank lines and comment-only lines do not change the block.
- Put spaces around operators. For example, `amount - paid` and `amount / paid` work as arithmetic. The AlchLang lexer can read `amount-paid` as one token and `amount/paid` as a file reference.
- Case matters. `Bool` names a type, `true` is a value and `"true"` is a string.

| Terminal | Form | Example |
| --- | --- | --- |
| `NAME` | ASCII letter or underscore, then ASCII letters, digits or underscores. Exclusions below. | `Review_2` |
| `STEP_NAME` | Lowercase ASCII letter, then lowercase letters, digits or hyphens | `account-missing` |
| `PROTOCOL_NAME` | ASCII letter, then letters, digits, underscores or hyphens | `Review-v1` |
| `NATURAL` | `0` or decimal digits starting with 1–9 | `42` |
| `JSON_STRING` | Double-quoted JSON string with valid Unicode scalar values | `"Review needed"` |
| `REFERENCE_COMPONENT` | Identifier-like component allowing hyphens after the first character, or digits | `profile-v1` |
| `REFERENCE` | A path or qualified reference token. A dotted filename can also use `basename-reference`. | `contracts/profile.json` |

The [AlchLang recognizer](../../implementation/alchlang/src/commerce-source-syntax.ts) excludes `NEWLINE`, `INDENT`, `DEDENT` and these [reserved spellings](../../implementation/alchlang/src/commerce-source-grammar.ts) from `NAME`.

```text
map filter fold indexed-fold repeat while-bounded until-bounded range sort match true false none
```

For the precise path-token rules, compare the [AlchLang lexer](../../implementation/alchlang/src/commerce-source-lexer.ts) with the [Core recognizer](../../implementation/cli/src/commerce/commerce-core-syntax.ts). A reference still needs to resolve in the selected input files.

### How to read the grammar

In the panels, quoted text is literal. Commas outside quotes mean sequence, `|` means a choice, `[ ]` means optional, `{ }` means zero or more, and `( )` groups items. A semicolon ends a production. Write punctuation in a source file only where the grammar quotes it. Uppercase names stand for lexer tokens.

For example, `parameter, { parameter }` requires at least one input. `{ parameter }` alone allows zero. Section breaks inside a production are for readability.

## Modules and imports

A file starts with one module header, then any imports, then at least one declaration. The [module reader](../../implementation/alchlang/src/commerce-source-parser.ts) prefixes ordinary declaration names with the module name. An Entry keeps its exact declared name, so examples spell it out as `CustomerSuccess.ReadAccountEntry`.

In the [shared architecture profile](../../implementation/cli/examples/technical-profile-source/architecture-shared.alch), `use Profiles.Library.Node, Edge` imports `Profiles.Library.Node` and `Profiles.Library.Edge`. The first imported item on each line must be qualified. Later short names inherit the most recent module on that line. Aliases must be unique. Pass the referenced file to the checker too.

<details>
<summary>Exact grammar · source</summary>

```ebnf
source = module-header, NEWLINE, { import-line, NEWLINE }, declaration, { declaration } ;
module-header = "module", qualified-name, "version", "1" ;
import-line = "use", qualified-name, { ",", qualified-name } ;
qualified-name = NAME, { ".", NAME } ;
name-list = qualified-name, { ",", qualified-name } ;
step-name = STEP_NAME ;
permission-name = step-name, { ".", step-name } ;
natural = NATURAL ;
json-string = JSON_STRING ;
reference = REFERENCE | basename-reference ;
basename-reference = REFERENCE_COMPONENT, ".", REFERENCE_COMPONENT, { ".", REFERENCE_COMPONENT } ;
```

</details>

## Types and bindings

| Spelling | Read it as |
| --- | --- |
| `UInt64`, `Bool`, `String` | Unsigned 64-bit integer, Boolean or string. The generic JSON wire form for `UInt64` is a decimal string. |
| `Request` or `ReviewDesk.Request` | A local, imported or qualified type |
| `optional<Request>` | A request or absence |
| `List<Item,8>` | Up to eight items |
| `literal "accepted"` | One specific string |
| `outcome<ApprovalState,Bool,0>` | A state proposal with no intents |

An input uses `input item Item`. A context declaration uses `context actor Auth.Principal`. A local collection binder uses a colon, as in `item:Item`. The module reader limits list maxima to 1–100 and intent maxima to 0–100. The profile can further restrict their use.

<details>
<summary>Exact grammar · type</summary>

```ebnf
type = "UInt64" | "Bool" | "String" | qualified-name
     | "optional", "<", type, ">" | "List", "<", type, ",", natural, ">"
     | "literal", json-string | "outcome", "<", type, ",", type, ",", natural, ">" ;
binder = NAME, ":", type ;
parameter = "input", NAME, type, NEWLINE ;
context = "context", NAME, qualified-name, NEWLINE ;
declaration = record-declaration | enum-declaration | rule-declaration
            | calculation-declaration | mapping-declaration | policy-declaration
            | machine-declaration | operation-declaration | query-declaration
            | workflow-declaration | generic-workflow-declaration | interface-declaration | entry-declaration
            | claim-declaration ;
```

</details>

## Records and enums

A field is a name followed by a type. Put `identity` and `unique` constraints on their own lines. The module reader treats `identity id` as metadata even though it resembles a field.

The [ReviewDesk decision](../../implementation/alchlang/examples/generic-decision/business.alch) uses both a validated string and an enum with payloads. These are excerpts. Other excerpts below also rely on the surrounding module.

```alch
value-object Label:
  carrier String
  utf8-bytes 1..32
  unicode-scalars 1..16
  pattern "^[a-z0-9]{1,16}$"
```

```alch
enum ReviewResult:
  variant Scored total UInt64
  variant Empty marker Bool
```

A string carrier cannot also declare record fields. Choose either `value` members or `variant` members in one enum. Repeated labels and duplicate wire values fail. The versioned Event form has three clause slots. Use them for payload, origin and destination. Further checks decide which combinations can be delivered.

<details>
<summary>Exact grammar · record-declaration</summary>

```ebnf
record-declaration = ("entity" | "value-object" | "event"), NAME, ":", NEWLINE,
                     INDENT, record-clause, { record-clause }, DEDENT
                   | "event", NAME, "version", natural, ":", NEWLINE,
                     INDENT, event-clause, event-clause, event-clause, DEDENT ;
event-clause = "payload", type, NEWLINE
             | "from", qualified-name, NEWLINE
             | "delivered-to", qualified-name, NEWLINE ;
record-clause = NAME, type, NEWLINE | "version", natural, NEWLINE
              | "identity", name-list, NEWLINE | "unique", name-list, NEWLINE
              | "immutable", ("all" | name-list), NEWLINE
              | "invariant", expression, NEWLINE | refinement-clause ;
refinement-clause = "carrier String", NEWLINE
                 | "representation transparent-scalar", NEWLINE
                 | "unicode well-formed-scalars", NEWLINE
                 | "utf8-bytes", natural, "..", natural, NEWLINE
                 | "unicode-scalars", natural, "..", natural, NEWLINE
                 | "pattern", json-string, NEWLINE
                 | "equality exact-scalar-sequence", NEWLINE
                 | "normalization none", NEWLINE | "case-fold none", NEWLINE
                 | "trim none", NEWLINE ;
enum-declaration = "enum", NAME, ":", NEWLINE, INDENT, enum-item,
                   { enum-item }, DEDENT ;
enum-item = "value", NAME, [ "wire", json-string ], NEWLINE
          | "variant", NAME, { NAME, type }, NEWLINE ;
```

</details>

## Expressions and calls

Read the following groups from tightest binding to loosest. Parentheses override grouping. See the [expression parser](../../implementation/alchlang/src/commerce-source-expression.ts).

| Group | Operators | Example |
| --- | --- | --- |
| Member selection | `.` | `request.note` |
| Negation | `not` | `not request.flagged` |
| Product | `*`, `/` | `amount * 2` |
| Sum | `+`, `-` | `amount - paid` |
| Comparison | `==`, `!=`, `<`, `<=`, `>`, `>=`, `in` | `score in [1,2,3]` |
| Conjunction | `and` | `low <= score and score <= high` |
| Disjunction | `or` | `manual or urgent` |
| Implication | `implies` | `approved implies verified` |

Implication groups to the right. Repeated arithmetic operators at the same level group to the left. A comparison takes one operator. Use two comparisons joined by `and` for a range. Membership takes a list expression. A leading minus is outside this grammar.

A call uses either positional arguments (`Total(request)`) or named arguments (`Total(request=request)`). Keep one style within the call. The same syntax admits constructors like `ReviewResult.Scored(total=10)`. The checker resolves the name, inputs and types. A call that parses can still require capabilities or exceed arithmetic bounds.

<details>
<summary>Exact grammar · expression</summary>

```ebnf
expression = implication ;
implication = disjunction, [ "implies", implication ] ;
disjunction = conjunction, { "or", conjunction } ;
conjunction = comparison, { "and", comparison } ;
comparison = sum, [ ("==" | "!=" | "<" | "<=" | ">" | ">="), sum
                  | "in", list-expression ] ;
sum = product, { ("+" | "-"), product } ;
product = unary, { ("*" | "/"), unary } ;
unary = [ "not" ], postfix ;
postfix = primary, { ".", NAME } ;
primary = natural | "true" | "false" | json-string | "none" | qualified-name
        | list-expression | "(", expression, ")" | invocation
        | map-expression | filter-expression | fold-expression | indexed-fold-expression
        | repeat-expression | condition-loop-expression | range-expression
        | sort-expression | optional-match | inline-match ;
list-expression = "[", [ expression, { ",", expression } ], "]" ;
invocation = callable, "(", [ arguments ], ")" ;
callable = qualified-name | intrinsic ;
intrinsic = "checked-add" | "checked-subtract" | "checked-multiply" | "checked-divide"
          | "some" | "present" | "absent" | "require-some" | "require-variant"
          | "length" | "tag" | "all-unique-exact" | "length-utf8" | "length-scalars" ;
arguments = expression, { ",", expression } | named-argument, { ",", named-argument } ;
named-argument = NAME, "=", expression ;
```

</details>

## Collections and bounded loops

In the [decision example](../../implementation/alchlang/examples/generic-decision/business.alch), `filter` keeps eligible items, `map` converts each item to a score and `fold` adds those scores. In the last expression, `0` is the starting value, `total` is the running sum and `score` is the current element.

```alch
calculation Total:
  pure
  input request Request
  result UInt64
  expression fold(Scores(request),0,total:UInt64,score:UInt64 => total + score)
```

`indexed-fold` adds a third binder. `repeat`, `while-bounded`, `until-bounded` and `range` require an explicit `max`. `sort` accepts a field with direction and mode, or a binder that produces an ordered list of sort keys. The profile decides which forms can run and how much work is allowed. Check the [computation contract](../../implementation/cli/docs/COMMERCE-COMPUTATION-V2.md) for the applicable limits.

<details>
<summary>Exact grammar · map-expression</summary>

```ebnf
map-expression = "map", "(", expression, ",", binder, "=>", expression, ")" ;
filter-expression = "filter", "(", expression, ",", binder, "=>", expression, ")" ;
fold-expression = "fold", "(", expression, ",", expression, ",", binder,
                  ",", binder, "=>", expression, ")" ;
indexed-fold-expression = "indexed-fold", "(", expression, ",", expression,
                          ",", binder, ",", binder, ",", binder, "=>", expression, ")" ;
repeat-expression = "repeat", "(", expression, ",", "max", natural, ",", expression,
                    ",", binder, ",", binder, "=>", expression, ")" ;
condition-loop-expression = ("while-bounded" | "until-bounded"), "(", "max", natural,
                            ",", expression, ",", binder, ",", expression,
                            "=>", expression, ")" ;
range-expression = "range", "(", expression, ",", expression, ",", expression,
                   ",", "max", natural, ")" ;
sort-expression = "sort", "(", expression, ",", NAME, direction, sort-mode, ")"
                | "sort", "(", expression, ",", binder, "=>", "[", sort-key,
                  { ",", sort-key }, "]", ")" ;
sort-key = expression, direction, sort-mode ;
direction = "ascending" | "descending" ;
sort-mode = "numeric" | "lexical" | "natural" | "binary-utf8" ;
```

</details>

## Matching

`match request.note some(note) => note.manual else none` binds `note` only for the present case. An inline pattern match also ends in `else`. A block match belongs in an `expression-value` slot, such as a Calculation's `expression`. Indent its cases below the colon.

<details>
<summary>Exact grammar · optional-match</summary>

```ebnf
optional-match = "match", expression, "some", "(", NAME, ")", "=>", expression,
                 "else", expression ;
inline-match = "match", postfix, pattern-list, "=>", expression, "else", expression ;
pattern-list = pattern, { ",", pattern } ;
pattern = qualified-name, [ "(", NAME, ")" ] | "true" | "false" ;
expression-value = expression, NEWLINE | "match", expression, ":", NEWLINE, INDENT,
                   match-case, { match-case }, DEDENT ;
match-case = (pattern-list | "otherwise"), "=>", expression, NEWLINE ;
```

</details>

## Rules and calculations

A Rule's result is implicitly `Bool`. A Calculation starts with `pure` and declares its result type. If present, `rounding` goes before the expression and `on-evaluation-error` goes after it. Use [the complete Rule](#read-a-complete-module) and [the Total calculation](#collections-and-bounded-loops) to compare the shapes.

<details>
<summary>Exact grammar · rule-declaration</summary>

```ebnf
rule-declaration = "rule", NAME, ":", NEWLINE, INDENT, { parameter },
                   "expression", expression-value, DEDENT ;
calculation-declaration = "calculation", NAME, ":", NEWLINE, INDENT, "pure", NEWLINE,
                          { parameter }, "result", type, NEWLINE,
                          [ "rounding", ("floor" | "ceil" | "reject"), NEWLINE ],
                          "expression", expression-value,
                          [ "on-evaluation-error", failure-action, NEWLINE ], DEDENT ;
```

</details>

## Mappings and policies

A Mapping declares `target` and `total true`. Follow any preconditions with one body. Use field assignments to build a record, ordered cases to select a value or one expression to return a whole value.

A Policy's ordered cases call named behavior. A flagged request uses `PriorityTotal` here. The fallback handles every other request.

```alch
policy SelectTotal:
  input request Request
  result UInt64
  ordered-cases:
    priority when request.flagged -> PriorityTotal(request=request)
    otherwise -> Total(request=request)
```

Notice the arrows. `field total <- SelectTotal(request)` fills a field. `->` points to a selected result. `=>` separates a binder or pattern from its expression. An ordered Mapping case has a step name even before `otherwise`. A Policy's final `otherwise` has no step name.

<details>
<summary>Exact grammar · mapping-declaration</summary>

```ebnf
mapping-declaration = "mapping", NAME, ":", NEWLINE, INDENT, { parameter },
                      "target", type, NEWLINE, "total true", NEWLINE,
                      { "requires", expression, NEWLINE }, mapping-body, DEDENT ;
mapping-body = [ "preserve", name-list, NEWLINE ], field-binding, { field-binding }
             | "ordered-cases:", NEWLINE, INDENT, ordered-case, { ordered-case }, DEDENT
             | "expression", expression-value ;
field-binding = "field", NAME, "<-", expression, NEWLINE ;
ordered-case = step-name, "when", expression, "->", expression, NEWLINE
             | step-name, "otherwise", "->", expression, NEWLINE ;
policy-declaration = "policy", NAME, ":", NEWLINE, INDENT, { parameter },
                     "result", type, NEWLINE, "ordered-cases:", NEWLINE, INDENT,
                     policy-case, { policy-case }, "otherwise", "->", invocation, NEWLINE,
                     DEDENT, DEDENT ;
policy-case = step-name, "when", expression, "->", invocation, NEWLINE ;
```

</details>

## State machines

In the [approval example](../../implementation/alchlang/examples/generic-decision/business.alch), `transition Draft Submit when CanApprove(state,event) -> Approved` names the current state, incoming signal, guard and proposed next state. The machine also declares its initial state, optional terminal states and fallback. Calling `Approval.propose(request.state,request.signal)` returns an outcome. Saving it needs a separate write.

<details>
<summary>Exact grammar · machine-declaration</summary>

```ebnf
machine-declaration = "state-machine", NAME, ":", NEWLINE, INDENT,
                      "state", type, NEWLINE, "input", type, NEWLINE,
                      "initial", qualified-name, NEWLINE,
                      [ "terminal", name-list, NEWLINE ], machine-transition,
                      { machine-transition }, "otherwise", ("stay" | "reject", step-name),
                      NEWLINE, DEDENT ;
machine-transition = "transition", qualified-name, qualified-name,
                     [ "when", expression ], "->", qualified-name, NEWLINE ;
```

</details>

## Operations

Start with the inputs and any trusted context, then give the output type. Choose one body. Most examples use ordinary statements. The [native and replay protocols](#native-and-replay-protocols) are special alternatives.

Here is [Customer Success](../../implementation/cli/examples/technical-profile-source/customer-success-example/business.alch) from lookup through commit. First follow `account` into `EvaluateRenewal`. Its result, `accepted`, becomes the stored value. The Operation returns the value after the transaction.

```alch
operation ReviewRenewal:
  input request ReviewRequest
  output RenewalReview
  read account from CustomerSuccess.ReadAccountEntry(accountId=request.accountId)
    on-missing reject account-missing
    on-unavailable fail account-unavailable
  call accepted EvaluateRenewal(account=account,request=request)
  transaction RecordReview:
    atomic-participants StoredRenewalReview
    create stored StoredRenewalReview:
      reviewId <- request.reviewId
      value <- accepted
    on-unique-conflict reject review-already-recorded
    on-proven-rollback fail storage-rolled-back
    on-unknown-commit fail outcome-unknown
  return stored.value
```

`reject` gives a business reason. `fail` reports an operational failure. `return` supplies a result. A `read-set` collects bindings across items and requires `validate-all-before-writes`. A `when` block can nest statements, with an optional `otherwise:` block at the same indentation as `when`.

<details>
<summary>Exact grammar · operation-declaration</summary>

```ebnf
operation-declaration = "operation", NAME, ":", NEWLINE, INDENT,
                        { parameter | context }, "output", type, NEWLINE,
                        ( operation-statements | native-capture-body | replay-protocol ), DEDENT ;
operation-statements = operation-statement, { operation-statement } ;
operation-statement = enforce-statement | preflight | guard | let-statement | read-statement | call-statement
                    | condition-statement | present-statement | when-statement
                    | read-set | transaction | return-statement | acknowledgement ;
enforce-statement = "enforce", invocation, NEWLINE ;
preflight = "preflight contract", qualified-name, NEWLINE ;
guard = "requires", expression, [ "on-false", action ], NEWLINE ;
let-statement = "let", NAME, "=", (expression | "count", qualified-name), [ "on-error", action ], NEWLINE ;
read-statement = "read", NAME, qualified-name, "by", bindings, NEWLINE,
                 [ ( INDENT, read-handler, { read-handler }, DEDENT )
                   | ( read-handler, { read-handler } ) ]
               | "read", NAME, "from", invocation, NEWLINE,
                 [ ( INDENT, read-handler, { read-handler }, DEDENT )
                   | ( read-handler, { read-handler } ) ] ;
bindings = NAME, "=", expression, { ",", NAME, "=", expression } ;
read-handler = ("on-missing" | "on-unavailable" | "on-malformed"), action, [ "; do-not-ack" ], NEWLINE ;
call-statement = "call", NAME, invocation, NEWLINE,
                 [ INDENT, call-handler, { call-handler }, DEDENT ] ;
call-handler = ("on-transport-error" | "on-invalid-response" | "on-error"), action, NEWLINE ;
condition-statement = "on", (expression | pattern-list | postfix, pattern-list),
                      [ "when", expression ], action, [ before-order ], NEWLINE ;
present-statement = "on-present", [ postfix ],
                    ( "require", expression, "else", action, NEWLINE
                    | action, [ before-order ], NEWLINE | transaction ) ;
when-statement = "when", expression, ":", NEWLINE, INDENT, operation-statements,
                 DEDENT, [ "otherwise:", NEWLINE, INDENT, operation-statements, DEDENT ] ;
before-order = "before", step-name, { ",", step-name } ;
return-statement = ("return" | "returns"), expression, NEWLINE ;
failure-action = ("reject" | "fail"), step-name ;
action = "return", expression | failure-action ;
read-set = "read-set", NAME, ":", NEWLINE, INDENT,
           "for", NAME, "in", expression, ":", NEWLINE, INDENT,
           operation-statements, "bind", collected-bindings, NEWLINE, DEDENT,
           "validate-all-before-writes", NEWLINE, DEDENT ;
collected-bindings = collected-binding, { ",", collected-binding } ;
collected-binding = NAME, [ "=", expression ] ;
```

</details>

## Transactions

A transaction lists its atomic participants first. A `create` can take assignments or an entire value. An `update` can use key bindings plus an expected version, or a prior binding. `record-event` assigns event fields. `emit` takes a payload expression.

The example above distinguishes a proven rollback from an unknown commit. After an unknown commit, the caller still needs evidence of the original outcome. The [atomic application guide](../../implementation/cli/docs/GENERIC-APPLICATIONS.md#commit-the-decision-atomically-c08-candidate) describes the runtime requirements.

<details>
<summary>Exact grammar · transaction</summary>

```ebnf
transaction = "transaction", NAME, ":", NEWLINE, INDENT,
              "atomic-participants", name-list, NEWLINE,
              transaction-statement, { transaction-statement }, DEDENT ;
transaction-statement = enforce-statement | mutation | emit-statement | transaction-loop | transaction-condition
                      | let-statement | transaction-guard | transaction-handler ;
transaction-guard = "require-absent", qualified-name, bindings, NEWLINE
                  | "require-retained-record-capacity", natural, NEWLINE
                  | guard ;
mutation = "create", NAME, qualified-name, ":", NEWLINE, INDENT,
            assignments, DEDENT
         | "create", NAME, qualified-name, "from", expression, NEWLINE
         | "update", NAME, qualified-name, "by", bindings, "expected-version", expression,
           ":", NEWLINE, INDENT, assignments, DEDENT
         | "update", NAME, qualified-name, "from", NAME,
           ":", NEWLINE, INDENT, assignments, DEDENT
         | "record-event", NAME, qualified-name, ":", NEWLINE, INDENT, assignments, DEDENT ;
emit-statement = "emit", qualified-name, "payload", expression, NEWLINE ;
assignments = NAME, "<-", expression, NEWLINE, { NAME, "<-", expression, NEWLINE } ;
transaction-loop = "for", NAME, "in", expression, ":", NEWLINE, INDENT,
                    transaction-statement, { transaction-statement }, DEDENT ;
transaction-condition = "when", expression, ":", NEWLINE, INDENT,
                         transaction-statement, { transaction-statement }, DEDENT,
                         [ "otherwise:", NEWLINE, INDENT, transaction-statement,
                           { transaction-statement }, DEDENT ] ;
transaction-handler = ("on-version-conflict" | "on-unique-conflict" | "on-proven-rollback"
                       | "on-unknown-commit" | "on-arithmetic-error" | "on-invariant-error"), transaction-recovery,
                       [ "retaining original scope, fingerprint" ], [ "; do-not-ack" ], NEWLINE ;
transaction-recovery = action | "rollback-all then", action
                     | "resolve original replay-record; never create second order"
                     | "reread original inbox"
                     | "rollback-all then reread original inbox-or-shipment" ;
acknowledgement = "acknowledge after committed", qualified-name, "receipt", NEWLINE ;
```

</details>

## Queries

A local Query declares the source and joins, output, filter and projection or handlers. A delegated Query names the invocation that supplies the answer. In this [Customer Success read](../../implementation/cli/examples/technical-profile-source/customer-success-example/business.alch), a successful lookup with no matching record produces `none`. An unavailable store produces a failure.

```alch
query ReadRenewalReview:
  input reviewId UInt64
  source stored StoredRenewalReview
  output optional<RenewalReview>
  where stored.reviewId == reviewId
  project stored.value
  on-missing return none
  on-unavailable fail review-unavailable
```

<details>
<summary>Exact grammar · query-declaration</summary>

```ebnf
query-declaration = "query", NAME, ":", NEWLINE, INDENT, { parameter | context },
                    ( local-query | delegated-query | native-inspect-body ), DEDENT ;
local-query = "source", NAME, qualified-name, { "join", NAME, qualified-name,
               "on", expression }, NEWLINE, "output", type, NEWLINE,
              "where", expression, NEWLINE, query-clause, { query-clause } ;
query-clause = "project", expression, NEWLINE | "require", expression, "else", action, NEWLINE
             | read-handler | "effects none", NEWLINE ;
delegated-query = ( "output", type, NEWLINE, "delegates", invocation, NEWLINE
                 | "delegates", invocation, NEWLINE, "output", type, NEWLINE ),
                 [ "effects none", NEWLINE ] ;
```

</details>

## Entries and access

An Entry declares its target, interaction, optional binding and access clauses. In [ReviewDesk](../../implementation/alchlang/examples/generic-http/business.alch), the Entry requires permission. The Query also checks that the stored owner matches the authenticated customer. Read both when reviewing which records a user may see.

```alch
entry ReviewDesk.ReadHttpOwnedRequestEntry:
  invokes ReviewDesk.ReadHttpOwnedRequest
  interaction request-response
  access:
    authenticated customer
    permission review.read-owned
    auth-resource review
    auth-action read-owned
    auth-scope review-desk
```

The declaration expresses a requirement. A configured host must provide the authenticated identity and enforce the decision. [Connected applications](../guide/connected-applications.md) shows why the same distinction matters for retrieval.

<details>
<summary>Exact grammar · entry-declaration</summary>

```ebnf
entry-declaration = "entry", qualified-name, ":", NEWLINE, INDENT,
                    "invokes", qualified-name, NEWLINE,
                    "interaction", ("request-response" | "event", [ qualified-name ]), NEWLINE,
                    [ "bind", NAME, "<-", expression, NEWLINE ],
                    "access:", NEWLINE, INDENT, access-clause, { access-clause }, DEDENT, DEDENT ;
access-clause = "authenticated", ("customer" | "service" | "operator" | "relay"), NEWLINE
              | "permission", permission-name, NEWLINE
              | ("auth-resource" | "auth-scope" | "caller" | "producer"), step-name, NEWLINE
              | "auth-action", permission-name, NEWLINE | "auth-route", reference, NEWLINE
              | "context", qualified-name, NEWLINE | "native-requires", reference, NEWLINE
              | "current-action before replay-and-effects", NEWLINE
              | "resource-binding", NAME, qualified-name, "from", reference, NEWLINE
              | "resource-condition", expression, NEWLINE
              | "on-resource-false reject forbidden before effects", NEWLINE
              | "on-resource-missing-or-false missing resource-not-found before projection", NEWLINE
              | "principal-from registered authenticated subject, never request fields", NEWLINE
              | "worker-from original registered local lifecycle owner", NEWLINE
              | "invocation-decision fresh and separate from worker lifetime capability", NEWLINE
              | "occurrence-from original registered event ingress", NEWLINE
              | "acknowledge after committed inbox-and-result", NEWLINE ;
```

</details>

## Workflows

Both forms begin with `workflow` and an owner. The `scope` line determines how to read the rest.

- `cross-service` names an inbox, durable state, ownership and recovery rules. The snapshot, claim and observation operations precede the resume table, steps and terminal conditions. Several lines are fixed phrases that must match the production exactly.
- `generated-recoverable` names a profile and a start point. Each step invokes an Entry or awaits an Event. A step can specify compensation or how to handle an uncertain remote outcome.

**Parser difference.** Both syntax recognizers accept the compact `generated-recoverable` form. [Core reconstruction](../../implementation/cli/src/commerce/commerce-core-reconstruction.ts) maps both forms to Workflow. The [AlchLang module reader](../../implementation/alchlang/src/commerce-source-parser.ts) maps only `workflow-declaration` and reports `UnsupportedCapability` for `generic-workflow-declaration`. Check the actual command path before selecting this form. See also [opening a generated Workflow](../../implementation/cli/docs/GENERIC-APPLICATIONS.md#open-a-generated-workflow-through-the-public-api).

<details>
<summary>Exact grammar · workflow-declaration</summary>

```ebnf
workflow-declaration = "workflow", NAME, ":", NEWLINE, INDENT,
                       "owner", step-name, NEWLINE, "scope cross-service", NEWLINE,
                       { parameter | context }, "correlation", expression, NEWLINE,
                       "input-entry", qualified-name, NEWLINE,
                       "input-producer", step-name, NEWLINE,
                       "input-inbox identity", name-list, "compare", expression, NEWLINE,
                       "durable-state", qualified-name, NEWLINE,
                       "ownership compare-and-set", name-list, NEWLINE,
                       "recovery no-lease-steal; native quiescent-predecessor evidence required", NEWLINE,
                       "input-ack after inbox-and-work-schedule commit", NEWLINE,
                       snapshot-driver, claim-driver, observation-driver, resume-block,
                       workflow-step, { workflow-step }, workflow-terminal,
                       { workflow-terminal }, DEDENT ;
driver-input = "input", NAME, "<-", expression, NEWLINE ;
driver-result = "result", NAME, type, NEWLINE ;
snapshot-driver = "snapshot-operation", qualified-name, NEWLINE, INDENT,
                   { driver-input }, driver-result, "require", expression, NEWLINE,
                   "immutable-inputs", name-list, NEWLINE,
                   "before-each-step reread current order/progress versions and ownership", NEWLINE,
                   "on-missing", failure-action, NEWLINE,
                   "on-unavailable suspend same-state", NEWLINE, DEDENT ;
claim-driver = "claim-operation", qualified-name, NEWLINE, INDENT,
                { driver-input }, driver-result,
                "bind-native-claim worker to committed claim before dispatch", NEWLINE,
                "on-contention stop-this-worker", NEWLINE,
                "on-unknown suspend ownership-unresolved", NEWLINE, DEDENT ;
observation-driver = "observation-operation", qualified-name, NEWLINE, INDENT,
                      { driver-input }, driver-result,
                      "after-observation reread snapshot; then-target requires observed.fresh and matching current state, otherwise resume", NEWLINE,
                      "on-contention reread snapshot then reapply original observation; never repeat remote call", NEWLINE,
                      "on-unknown invokes", invocation,
                      "; no fresh continuation ticket or rollback inference", NEWLINE,
                      "on-evidence-conflict persist EvidenceConflict using original step command", NEWLINE, DEDENT ;
resume-block = "resume:", NEWLINE, INDENT, resume-case, { resume-case }, DEDENT ;
resume-case = qualified-name, [ "when", expression ], "->", workflow-action, NEWLINE ;
workflow-action = step-name | "finish", step-name | "suspend", qualified-name
                | "suspend", step-name | "resume" | "stop-this-worker" ;
workflow-step = "step", step-name, ":", NEWLINE, INDENT,
                 ( remote-step | local-step | review-step ), DEDENT ;
remote-step = "invokes", qualified-name, NEWLINE, { driver-input }, driver-result,
               step-branch, { step-branch } ;
step-branch = "on", pattern-list, [ "when", expression ], branch-action, NEWLINE
             | "on-success require", expression, "then", workflow-action, NEWLINE
             | "on-call-failure", branch-action, NEWLINE
             | "on-contention reread snapshot then resume", NEWLINE
             | "on-unavailable", workflow-action, NEWLINE
             | "on-evidence-conflict", branch-action, NEWLINE
             | "on-unknown continue", step-name,
               [ ";", ("do-not-release" | "do-not-assume-rollback") ], NEWLINE ;
branch-action = [ "require", expression, "then" ], workflow-action,
                 [ "retaining original", ("command" | "attempt") ],
                 [ ";", ("do-not-release" | "do-not-assume-rollback") ]
              | "observe", expression, "then", workflow-action ;
local-step = "local-observation", expression, NEWLINE,
              "commit-before", step-name, NEWLINE,
              "on-unknown inspect original observation before any provider dispatch", NEWLINE,
              "next", step-name,
              "only after fresh acknowledged local commit or native never-dispatched journal evidence", NEWLINE ;
review-step = "requires persisted", expression, NEWLINE, "suspend", step-name, NEWLINE ;
workflow-terminal = "terminal", step-name, ":", NEWLINE, INDENT,
                    "require persisted", expression, NEWLINE, "effects none", NEWLINE, DEDENT ;
```

</details>

<details>
<summary>Exact grammar · generic-workflow-declaration</summary>

```ebnf
generic-workflow-declaration = "workflow", NAME, ":", NEWLINE, INDENT,
                               "owner", step-name, NEWLINE,
                               "scope generated-recoverable", NEWLINE,
                               "profile", reference, NEWLINE,
                               parameter, { parameter },
                               "correlation", NAME, NEWLINE,
                               "durable-state", qualified-name, NEWLINE,
                               "start", qualified-name, NEWLINE,
                               generic-workflow-step, { generic-workflow-step },
                               "recovery needed-compensations-only reverse-completion", NEWLINE,
                               DEDENT ;
generic-workflow-step = local-workflow-step | provider-workflow-step | event-workflow-step | plain-workflow-step ;
plain-workflow-step = "step", step-name, "invokes", qualified-name, NEWLINE ;
local-workflow-step = "step", step-name, "invokes", qualified-name,
                      "compensate-with", qualified-name, NEWLINE ;
provider-workflow-step = "step", step-name, "invokes", qualified-name,
                         "on-unknown resume-original-command",
                         "on-definite-failure compensate", NEWLINE ;
event-workflow-step = "step", step-name, "awaits", qualified-name,
                      "delivered-to", qualified-name, NEWLINE ;
```

</details>

## Interfaces

Read `kind` first. An Interface can expose names, describe a service boundary, require a trusted host capability or tie together the inputs of an application. A `bounded-schema` declaration, for instance, names the values a capability exposes. The [capability example](../../implementation/alchlang/examples/generic-capabilities/business.alch) pairs those declarations with separately checked selections.

<details>
<summary>Exact grammar · interface-declaration</summary>

```ebnf
interface-declaration = "interface", NAME, ":", NEWLINE, INDENT,
                        "kind", interface-kind, NEWLINE,
                        interface-clause, { interface-clause }, DEDENT ;
interface-kind = "internal" | "external" | "bounded-schema" | "native-producer"
               | "trusted-context" | "native-auth-owner" | "technical-profile-family"
               | "application-composition" ;
interface-clause = "exposes", name-list, NEWLINE
                 | "visibility service-private owner", step-name, NEWLINE
                 | ("abi" | "signatures" | "fields" | "methods" | "variants"), reference, NEWLINE
                 | "custody", custody-kind, NEWLINE
                 | "serializable false", NEWLINE | "public-constructor forbidden", NEWLINE
                 | "implementation required-later-native-asset", NEWLINE
                 | "on-unresolved reject NativeImplementationUnavailable", NEWLINE
                 | "admission auth-foundation-authorization-admission-service", NEWLINE
                 | "decision auth-foundation-authorization-ready-decision.authorize", NEWLINE
                 | "protocol", PROTOCOL_NAME, NEWLINE
                 | ("request" | "result"), type, NEWLINE
                 | ("binding" | "family-contract" | "obligations"), reference, NEWLINE
                 | "input checked technical Craft model with original owner", NEWLINE
                 | "output derived candidate package with actual resolved native basis", NEWLINE
                 | "callbacks forbidden", NEWLINE | "unknown-primitive reject", NEWLINE
                 | "missing-producer reject", NEWLINE | value-domain-clause | application-clause ;
custody-kind = "private-registered-source-profile-callsite" | "private-registered-entry-auth-owner"
             | "private-registered-local-worker-owner" | "private-registered-service-entry-owner"
             | "private-registered-parent-call-store-worker-or-event-owner" ;
value-domain-clause = "scalar UInt64 wire canonical-decimal-string native bigint range",
                       natural, "..", natural, NEWLINE
                    | "scalar Bool wire boolean native boolean", NEWLINE
                    | "validates", type, "using", (qualified-name | "declared-refinement"
                       | "closed-enum" | "closed-fields-and-invariants"), NEWLINE
                    | "codec strict-utf8-duplicate-aware-json", NEWLINE
                    | "optional wire null-or-value native tagged-none-or-some", NEWLINE
                    | "on-invalid reject invalid-request before business invocation", NEWLINE ;
application-clause = "source", reference, NEWLINE
                    | "service", step-name, "module", qualified-name, NEWLINE
                    | ("entry-catalog" | "implementation"), qualified-name, NEWLINE
                    | application-reference, reference, NEWLINE
                    | "coordination-records", name-list, NEWLINE
                    | "required-output", output-kind, NEWLINE
                    | "formal-claims optional", NEWLINE | "hosting deferred", NEWLINE ;
application-reference = "parameters" | "http-bindings" | "external-bindings" | "external-config" | "value-domain" | "computation-bounds"
                      | "provider-protocol" | "authorization" | "native-obligations"
                      | "profile-family" | "coordination-contract" | "source-identities" ;
output-kind = "code" | "api-contracts" | "business-graph" | "system-graph" | "business-system-bridge" ;
```

</details>

## Formal claims

A claim names a language, a reference to a source file and the declarations it concerns. To assess a claim, check the selected backend, actual inputs and verification result separately. A declaration by itself supplies no proof.

<details>
<summary>Exact grammar · claim-declaration</summary>

```ebnf
claim-declaration = "formal-claim", NAME, ":", NEWLINE, INDENT,
                    "language", ("lean4" | "smtlib2" | "alloy" | "tla-plus" | "souffle"), NEWLINE,
                    "source", reference, NEWLINE, "targets", name-list, NEWLINE, DEDENT ;
```

</details>

## Native and replay protocols

These clauses describe fixed contracts for provider calls, inspection and replay. Even the English-looking sentences inside quotes are required tokens. For replay, follow the scope and fingerprint through the cases, retention policy and reconciliation rules. A new combination of words needs explicit grammar and runtime support.

<details>
<summary>Exact grammar · native-capture-body</summary>

```ebnf
native-capture-body = "native-protocol", qualified-name, NEWLINE,
                       "intent immutable", invocation, NEWLINE,
                       "same-key same-request returns current original-attempt status; never another effect", NEWLINE,
                       "same-key different-request fails ProviderRequestConflict without mutation", NEWLINE,
                       "may-return", name-list, NEWLINE,
                       "on-malformed-request fails ProviderInputRejected", NEWLINE,
                       "on-invalid-response fails ProviderProtocolRejected", NEWLINE,
                       "on-transport-failure fails ProviderTransportUnknown", NEWLINE ;
native-inspect-body = "output", type, NEWLINE, "native-protocol", qualified-name, NEWLINE,
                       "compare original request using", qualified-name, NEWLINE,
                       "on-existing returns current original-attempt status", NEWLINE,
                       "on-missing returns UnknownKey with exact supplied identity and no reference", NEWLINE,
                       "on-conflict fails ProviderRequestConflict", NEWLINE,
                       "effects none", NEWLINE ;
replay-protocol = "ordered-protocol:", NEWLINE, INDENT,
                  "validate request-shape before replay-read", NEWLINE,
                  "check current-action-access before replay-read", NEWLINE,
                  "scope", name-list, NEWLINE, "fingerprint", reference, NEWLINE, INDENT,
                  "fields", name-list, NEWLINE, "encoding", reference, NEWLINE,
                  "digest sha256", NEWLINE, "normalization none", NEWLINE, DEDENT,
                  "read replay-record by scope", NEWLINE, "apply", qualified-name, NEWLINE,
                  replay-contract-case, { replay-contract-case }, DEDENT,
                  replay-retention, replay-reconciliation ;
replay-contract-case = "on ReplayAccepted return stored", qualified-name, before-order, NEWLINE
                     | "on ReplayPending retain original command; no second execution", NEWLINE
                     | "on OutcomeUnknown retain original command; inspect authoritative record read-only", NEWLINE
                     | "on FingerprintConflict retain original record; no new-effects", NEWLINE
                     | "on CapacityUnavailable retain all existing records; no new-effects", NEWLINE
                     | "on EvaluateFreshQuote evaluate owned quote; atomically claim scope with local acceptance", NEWLINE ;
replay-retention = "retention:", NEWLINE, INDENT,
                   "capacity", natural, "per-orders-service", NEWLINE,
                   "lifetime scratch-cell-lifetime", NEWLINE,
                   "accepted never-evict", NEWLINE, "pending never-evict", NEWLINE,
                   "indeterminate never-evict", NEWLINE, "full reject-new-work", NEWLINE,
                   "key-reset forbidden", NEWLINE, "automatic-expiry forbidden", NEWLINE, DEDENT ;
replay-reconciliation = "reconciliation:", NEWLINE, INDENT,
                        "require current-action-access before authoritative-read", NEWLINE,
                        "validate original request-shape before authoritative-read", NEWLINE,
                        "read-only original scope, fingerprint", NEWLINE,
                        "accepted return original", qualified-name, NEWLINE,
                        "pending remain ReplayPending", NEWLINE,
                        "indeterminate remain OutcomeUnknown", NEWLINE,
                        "absent-after-uncertainty remain OutcomeUnknown", NEWLINE,
                        "proven-local-rollback retry original command with same scope, fingerprint", NEWLINE,
                        "unavailable remain OutcomeUnknown", NEWLINE, DEDENT ;
```

</details>

## Check a file

For the supported user path, start with [inspect and generate a Rule](../guide/alchlang.md#inspect-a-working-copy). To isolate a parser problem in a [prepared checkout](../guide/current-usage.md#before-you-run-an-example), run this diagnostic from the Lab root in Bash with Node. It reads a file and prints declaration kinds and names. It uses internal build files and performs no generation.

```bash
(
  cd workspaces/products/craft/implementation || exit 1
  node --input-type=module - alchlang/examples/generic-rule/business.alch <<'JS'
import { readFileSync } from 'node:fs'
import { parseCommerceSyntax } from './alchlang/dist/commerce-source-syntax.js'
import { parseCoreCommerceSyntax } from './cli/dist/commerce/commerce-core-syntax.js'
import { parseCommerceModuleSource } from './alchlang/dist/commerce-source-parser.js'

const path = process.argv[2]
const text = readFileSync(path, 'utf8')
parseCommerceSyntax(text, path)
console.log('AlchLang syntax passed')
parseCoreCommerceSyntax(text, path)
console.log('Core syntax passed')
const model = parseCommerceModuleSource(text, path)
for (const item of model.declarations) console.log(item.kind, item.id)
JS
)
```

Expected output for the starter file, which declares the same names as the edited version above.

```text
AlchLang syntax passed
Core syntax passed
ValueObject ReviewDesk.Request
Rule ReviewDesk.IsVerified
```

The two recognizers check the source independently. The final step builds AlchLang declarations and checks additional constraints. The [generic frontend](../../implementation/alchlang/src/generic-business-source.ts) further filters declarations according to capability flags on the [command paths](../../implementation/alchlang/src/generic-composition-cli.ts) that call it. Full validation still needs the selected profile, related files, type checks and bounds. A runtime test additionally needs the generated code and its required host resources.

## Diagnose a rejection

Try these changes **one at a time** in a temporary copy. Give the diagnostic a relative path under `implementation`. AlchLang diagnostics include the path and UTF-8 byte offsets, so a non-ASCII character can occupy more than one position.

| Change or symptom | What to check |
| --- | --- |
| `version 2` instead of `version 1` | AlchLang reports `UnsupportedCapability` for this module version. |
| `use Request` before the first declaration | Syntax alone permits a name. The module reader reports `UnknownReference` because the first import needs a module prefix. |
| Two fields named `verified` | The module reader reports `DuplicateSymbol`. Use a distinct field name. |
| `flagged List<Bool,0>` | The module reader reports `ResourceLimit`. Use a positive maximum supported by the selected profile. |
| `1 < 2 < 3` or `01` as an expression | `Syntax`. Split the comparison or remove leading zeros. |
| Parsing succeeds but generation refuses a feature | Compare the required declaration, operation and limits with the [selected profile](../guide/alchlang-profiles.md). |

### Limits that affect a file

Both lexers bound a file to 1 MiB and grouping depth to 64. The AlchLang lexer allows 100,000 tokens and a 32-level indentation stack including the root. Core allows 65,536 tokens and checks nonblank, non-comment lines against 4,096 UTF-16 code units and 128 leading spaces. A source must fit each stage it passes through.

The AlchLang module reader also limits a module to 256 ordinary declarations and 96 Entries, a record to 64 fields, an enum to 64 members and a callable to 128 inputs and 16 contexts. The [source capture path](../../implementation/alchlang/src/commerce-source-capture.ts) limits the complete input to 32 modules, 128 files and 4 MiB including assets. These are parser and capture limits. Profiles impose their own execution limits.

### Check the reference against the compiler

The panels under each topic reproduce all 141 productions from the [complete EBNF](../../implementation/cli/docs/COMMERCE-GRAMMAR-V1.ebnf) in source order. The [generated AlchLang grammar](../../implementation/alchlang/src/commerce-source-grammar.ts) and [generated Core grammar](../../implementation/cli/src/commerce/commerce-core-grammar.ts) each record the source digest. When the grammar changes, compare both digests, refresh the panels and rerun the examples.

[Back to declarations](#find-a-declaration) · [Customer Success walkthrough](../../COMPLETE-GUIDE.md) · [Profile guide](../guide/alchlang-profiles.md)
