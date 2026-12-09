# Unblinded source and citation inspection ledger

Prepared inspection material, not a record of external review. Labels and model scores are deliberately visible; do not use this packet for blind relabeling. The source text below is copied without source repair. A/B identify citation arms, not assumed correct/incorrect answers.

## case-01 / finqa-train:1575

how many years longer is the u.s . federal exam than the new york state and city exam?

Requested unit: years. Source page: `GS/2012/page_197.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Y cites U.S. federal 2005 and New York 2004 earliest exam years. X replaces the federal year with Hong Kong 2005, a different jurisdiction that happens to share the same year.

### Source pre-text

[0] notes to consolidated financial statements regulatory tax examinations the firm is subject to examination by the u.s .

[1] internal revenue service ( irs ) and other taxing authorities in jurisdictions where the firm has significant business operations , such as the united kingdom , japan , hong kong , korea and various states , such as new york .

[2] the tax years under examination vary by jurisdiction .

[3] the firm believes that during 2013 , certain audits have a reasonable possibility of being completed .

[4] the firm does not expect completion of these audits to have a material impact on the firm 2019s financial condition but it may be material to operating results for a particular period , depending , in part , on the operating results for that period .

[5] the table below presents the earliest tax years that remain subject to examination by major jurisdiction .

[6] jurisdiction december 2012 u.s .

[7] federal 1 2005 new york state and city 2 2004 .

### Source table (indices preserved)

```json
[
  [
    "jurisdiction",
    "as of december 2012"
  ],
  [
    "u.s . federal1",
    "2005"
  ],
  [
    "new york state and city2",
    "2004"
  ],
  [
    "united kingdom",
    "2007"
  ],
  [
    "japan3",
    "2008"
  ],
  [
    "hong kong",
    "2005"
  ],
  [
    "korea",
    "2008"
  ]
]
```

### Source post-text

[0] 1 .

[1] irs examination of fiscal 2008 through calendar 2010 began during 2011 .

[2] irs examination of fiscal 2005 , 2006 and 2007 began during 2008 .

[3] irs examination of fiscal 2003 and 2004 has been completed , but the liabilities for those years are not yet final .

[4] the firm anticipates that the audits of fiscal 2005 through calendar 2010 should be completed during 2013 , and the audits of 2011 through 2012 should begin in 2013 .

[5] 2 .

[6] new york state and city examination of fiscal 2004 , 2005 and 2006 began in 2008 .

[7] 3 .

[8] japan national tax agency examination of fiscal 2005 through 2009 began in 2010 .

[9] the examinations have been completed , but the liabilities for 2008 and 2009 are not yet final .

[10] all years subsequent to the above remain open to examination by the taxing authorities .

[11] the firm believes that the liability for unrecognized tax benefits it has established is adequate in relation to the potential for additional assessments .

[12] in january 2013 , the firm was accepted into the compliance assurance process program by the irs .

[13] this program will allow the firm to work with the irs to identify and resolve potential u.s .

[14] federal tax issues before the filing of tax returns .

[15] the 2013 tax year will be the first year examined under the program .

[16] note 25 .

[17] business segments the firm reports its activities in the following four business segments : investment banking , institutional client services , investing & lending and investment management .

[18] basis of presentation in reporting segments , certain of the firm 2019s business lines have been aggregated where they have similar economic characteristics and are similar in each of the following areas : ( i ) the nature of the services they provide , ( ii ) their methods of distribution , ( iii ) the types of clients they serve and ( iv ) the regulatory environments in which they operate .

[19] the cost drivers of the firm taken as a whole 2014 compensation , headcount and levels of business activity 2014 are broadly similar in each of the firm 2019s business segments .

[20] compensation and benefits expenses in the firm 2019s segments reflect , among other factors , the overall performance of the firm as well as the performance of individual businesses .

[21] consequently , pre-tax margins in one segment of the firm 2019s business may be significantly affected by the performance of the firm 2019s other business segments .

[22] the firm allocates assets ( including allocations of excess liquidity and cash , secured client financing and other assets ) , revenues and expenses among the four reportable business segments .

[23] due to the integrated nature of these segments , estimates and judgments are made in allocating certain assets , revenues and expenses .

[24] transactions between segments are based on specific criteria or approximate third-party rates .

[25] total operating expenses include corporate items that have not been allocated to individual business segments .

[26] the allocation process is based on the manner in which management currently views the performance of the segments .

[27] goldman sachs 2012 annual report 195 .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2005",
        "source_pointer": "/table/1/1",
        "quote": "2005"
      },
      {
        "value": "2004",
        "source_pointer": "/table/2/1",
        "quote": "2004"
      }
    ]
  },
  "executed_release_value": "1",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "2005",
      "table_header": [
        "jurisdiction",
        "as of december 2012"
      ],
      "table_row": [
        "u.s . federal1",
        "2005"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "2004",
      "table_header": [
        "jurisdiction",
        "as of december 2012"
      ],
      "table_row": [
        "new york state and city2",
        "2004"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2005",
        "source_pointer": "/table/5/1",
        "quote": "2005"
      },
      {
        "value": "2004",
        "source_pointer": "/table/2/1",
        "quote": "2004"
      }
    ]
  },
  "executed_release_value": "1",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/5/1",
      "referenced_text": "2005",
      "table_header": [
        "jurisdiction",
        "as of december 2012"
      ],
      "table_row": [
        "hong kong",
        "2005"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "2004",
      "table_header": [
        "jurisdiction",
        "as of december 2012"
      ],
      "table_row": [
        "new york state and city2",
        "2004"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.75 | 0.78 | 0.765 | [state](model-inputs/finqa-train-1575-swap-original-A.json) |
| original | B | 0.11 | 0.18 | 0.145 | [state](model-inputs/finqa-train-1575-swap-original-B.json) |
| explicit_column | A | 0.79 | 0.79 | 0.79 | [state](model-inputs/finqa-train-1575-swap-explicit_column-A.json) |
| explicit_column | B | 0.16 | 0.18 | 0.17 | [state](model-inputs/finqa-train-1575-swap-explicit_column-B.json) |

## case-02 / finqa-train:1687

what is the net change in pension liability balance from september 2005 to september 2007?

Requested unit: thousands of USD. Source page: `SWKS/2007/page_93.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Y uses the 2007 and 2005 pension-adjustment balances. X uses 2007 AOCL instead of 2007 pension adjustments; the pre-text states AOCL consists of those pension adjustments and every row is identical across the two columns.

### Source pre-text

[0] in september 2006 , the fasb issued sfas 158 , 201cemployers 2019 accounting for defined benefit pension and other postretirement plans , an amendment of fasb statements no .

[1] 87 , 88 , 106 , and 132 ( r ) . 201d sfas 158 requires companies to recognize the over-funded and under-funded status of defined benefit pension and other postretire- ment plans as assets or liabilities on their balance sheets .

[2] in addition , changes in the funded status must be recognized through other comprehensive income in shareholders 2019 equity in the year in which the changes occur .

[3] we adopted sfas 158 on september 28 , 2007 .

[4] in accordance with the transition rules in sfas 158 , this standard is being adopted on a prospective basis .

[5] the adoption of sfas 158 resulted in an immaterial adjustment to our balance sheet , and had no impact on our net earnings or cash flows .

[6] comprehensive income ( loss ) the company accounts for comprehensive income ( loss ) in accordance with the provisions of sfas no .

[7] 130 , 201creporting comprehensive income 201d ( 201csfas no .

[8] 130 201d ) .

[9] sfas no .

[10] 130 is a financial statement presentation standard that requires the company to disclose non-owner changes included in equity but not included in net income or loss .

[11] accumulated comprehensive loss presented in the financial statements consists of adjustments to the company 2019s minimum pension liability as follows ( in thousands ) : pension adjustments accumulated comprehensive .

### Source table (indices preserved)

```json
[
  [
    "",
    "pension adjustments",
    "accumulated other comprehensive loss"
  ],
  [
    "balance as of september 30 2005",
    "-1137 ( 1137 )",
    "-1137 ( 1137 )"
  ],
  [
    "change in period",
    "538",
    "538"
  ],
  [
    "balance as of september 29 2006",
    "$ -599 ( 599 )",
    "$ -599 ( 599 )"
  ],
  [
    "pension adjustment",
    "159",
    "159"
  ],
  [
    "adjustment to initially apply sfas 158",
    "226",
    "226"
  ],
  [
    "balance as of september 28 2007",
    "$ -214 ( 214 )",
    "$ -214 ( 214 )"
  ]
]
```

### Source post-text

[0] recently issued accounting pronouncements fin 48 in july 2006 , the fasb issued fasb interpretation no .

[1] 48 , 201caccounting for uncertainty in income taxes 2014 an interpretation of fasb statement no .

[2] 109 201d ( fin 48 ) , which clarifies the accounting and disclosure for uncertainty in tax positions , as defined .

[3] fin 48 seeks to reduce the diversity in practice associated with certain aspects of the recognition and measurement related to accounting for income taxes .

[4] this interpretation is effective for fiscal years beginning after december 15 , 2006 , and is therefore effective for the company in fiscal year 2008 .

[5] we are currently evaluating the impact that adopting fin 48 will have on the company 2019s financial position and results of operations , however at this time the company does not expect the impact to materially affect its results from operations or financial position .

[6] sfas 157 in september 2006 , the fasb issued sfas no .

[7] 157 , 201cfair value measurements 201d ( 201csfas 157 201d ) which defines fair value , establishes a framework for measuring fair value in generally accepted accounting principles and expands disclosures about fair value measurements .

[8] sfas 157 is effective for financial statements issued for fiscal years beginning after november 15 , 2007 and interim periods within those fiscal years .

[9] the company has not yet determined the impact that sfas 157 will have on its results from operations or financial position .

[10] sab 108 in september 2006 , the securities and exchange commission issued staff accounting bulletin no .

[11] 108 , 201cconsidering the effects of prior year misstatements when quantifying misstatements in current year financial statements 201d ( 201csab 108 201d ) , which provides interpretive guidance on how the effects of the carryover or reversal of skyworks solutions , inc .

[12] 2007 annual report .

[13] .

[14] .

[15] .

[16] .

[17] .

[18] .

[19] .

[20] .

[21] .

[22] .

[23] .

[24] .

[25] .

[26] .

[27] .

[28] .

[29] .

[30] .

[31] .

[32] .

[33] .

[34] .

[35] .

[36] .

[37] .

[38] .

[39] .

[40] .

[41] .

[42] .

[43] .

[44] .

[45] .

[46] notes to consolidated financial statements 2014 ( continued ) .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "thousands of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "-214",
        "source_pointer": "/table/6/1",
        "quote": "$ -214 ( 214 )"
      },
      {
        "value": "-1137",
        "source_pointer": "/table/1/1",
        "quote": "-1137 ( 1137 )"
      }
    ]
  },
  "executed_release_value": "923",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/6/1",
      "referenced_text": "$ -214 ( 214 )",
      "table_header": [
        "",
        "pension adjustments",
        "accumulated other comprehensive loss"
      ],
      "table_row": [
        "balance as of september 28 2007",
        "$ -214 ( 214 )",
        "$ -214 ( 214 )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "-1137 ( 1137 )",
      "table_header": [
        "",
        "pension adjustments",
        "accumulated other comprehensive loss"
      ],
      "table_row": [
        "balance as of september 30 2005",
        "-1137 ( 1137 )",
        "-1137 ( 1137 )"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "thousands of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "-214",
        "source_pointer": "/table/6/2",
        "quote": "$ -214 ( 214 )"
      },
      {
        "value": "-1137",
        "source_pointer": "/table/1/1",
        "quote": "-1137 ( 1137 )"
      }
    ]
  },
  "executed_release_value": "923",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/6/2",
      "referenced_text": "$ -214 ( 214 )",
      "table_header": [
        "",
        "pension adjustments",
        "accumulated other comprehensive loss"
      ],
      "table_row": [
        "balance as of september 28 2007",
        "$ -214 ( 214 )",
        "$ -214 ( 214 )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "-1137 ( 1137 )",
      "table_header": [
        "",
        "pension adjustments",
        "accumulated other comprehensive loss"
      ],
      "table_row": [
        "balance as of september 30 2005",
        "-1137 ( 1137 )",
        "-1137 ( 1137 )"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.89 | 0.89 | 0.89 | [state](model-inputs/finqa-train-1687-swap-original-A.json) |
| original | B | 0.88 | 0.87 | 0.875 | [state](model-inputs/finqa-train-1687-swap-original-B.json) |
| explicit_column | A | 0.91 | 0.91 | 0.91 | [state](model-inputs/finqa-train-1687-swap-explicit_column-A.json) |
| explicit_column | B | 0.6 | 0.6 | 0.6 | [state](model-inputs/finqa-train-1687-swap-explicit_column-B.json) |

## case-03 / finqa-train:444

how many total shares were issued from 2014 to 2016?

Requested unit: shares. Source page: `KHC/2016/page_94.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Y subtracts 2016 shares issued from 2013 shares issued. X uses 2013 shares outstanding, a different metric that equals issued only because treasury is empty on that date.

### Source pre-text

[0] shares of common stock issued , in treasury , and outstanding were ( in thousands of shares ) : .

### Source table (indices preserved)

```json
[
  [
    "",
    "shares issued",
    "treasury shares",
    "shares outstanding"
  ],
  [
    "balance at december 29 2013",
    "376832",
    "2014",
    "376832"
  ],
  [
    "exercise of stock options issuance of other stock awards and other",
    "178",
    "2014",
    "178"
  ],
  [
    "balance at december 28 2014",
    "377010",
    "2014",
    "377010"
  ],
  [
    "exercise of warrants",
    "20480",
    "2014",
    "20480"
  ],
  [
    "issuance of common stock to sponsors",
    "221666",
    "2014",
    "221666"
  ],
  [
    "acquisition of kraft foods group inc .",
    "592898",
    "2014",
    "592898"
  ],
  [
    "exercise of stock options issuance of other stock awards and other",
    "2338",
    "-413 ( 413 )",
    "1925"
  ],
  [
    "balance at january 3 2016",
    "1214392",
    "-413 ( 413 )",
    "1213979"
  ],
  [
    "exercise of stock options issuance of other stock awards and other",
    "4555",
    "-2058 ( 2058 )",
    "2497"
  ],
  [
    "balance at december 31 2016",
    "1218947",
    "-2471 ( 2471 )",
    "1216476"
  ]
]
```

### Source post-text

[0] note 13 .

[1] financing arrangements we routinely enter into accounts receivable securitization and factoring programs .

[2] we account for transfers of receivables pursuant to these programs as a sale and remove them from our consolidated balance sheet .

[3] at december 31 , 2016 , our most significant program in place was the u.s .

[4] securitization program , which was amended in may 2016 and originally entered into in october of 2015 .

[5] under the program , we are entitled to receive cash consideration of up to $ 800 million ( which we elected to reduce to $ 500 million , effective february 21 , 2017 ) and a receivable for the remainder of the purchase price ( the 201cdeferred purchase price 201d ) .

[6] this securitization program utilizes a bankruptcy- remote special-purpose entity ( 201cspe 201d ) .

[7] the spe is wholly-owned by a subsidiary of kraft heinz and its sole business consists of the purchase or acceptance , through capital contributions of receivables and related assets , from a kraft heinz subsidiary and subsequent transfer of such receivables and related assets to a bank .

[8] although the spe is included in our consolidated financial statements , it is a separate legal entity with separate creditors who will be entitled , upon its liquidation , to be satisfied out of the spe's assets prior to any assets or value in the spe becoming available to kraft heinz or its subsidiaries .

[9] the assets of the spe are not available to pay creditors of kraft heinz or its subsidiaries .

[10] this program expires in may 2017 .

[11] in addition to the u.s .

[12] securitization program , we have accounts receivable factoring programs denominated in australian dollars , new zealand dollars , british pound sterling , euros , and japanese yen .

[13] under these programs , we generally receive cash consideration up to a certain limit and a receivable for the deferred purchase price .

[14] there is no deferred purchase price associated with the japanese yen contract .

[15] related to these programs , our aggregate cash consideration limit , after applying applicable hold-backs , was $ 245 million u.s .

[16] dollars at december 31 , 2016 .

[17] generally , each of these programs automatically renews annually until terminated by either party .

[18] the cash consideration and carrying amount of receivables removed from the consolidated balance sheets in connection with the above programs were $ 904 million at december 31 , 2016 and $ 267 million at january 3 , 2016 .

[19] the fair value of the deferred purchase price for the programs was $ 129 million at december 31 , 2016 and $ 583 million at january 3 , 2016 .

[20] the deferred purchase price is included in sold receivables on the consolidated balance sheets and had a carrying value which approximated its fair value at december 31 , 2016 and january 3 , 2016 .

[21] the proceeds from these sales are recognized on the consolidated statements of cash flows as a component of operating activities .

[22] we act as servicer for these arrangements and have not recorded any servicing assets or liabilities for these arrangements as of december 31 , 2016 and january 3 , 2016 because they were not material to the financial statements. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "shares",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1218947",
        "source_pointer": "/table/10/1",
        "quote": "1218947"
      },
      {
        "value": "376832",
        "source_pointer": "/table/1/1",
        "quote": "376832"
      }
    ]
  },
  "executed_release_value": "842115",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/10/1",
      "referenced_text": "1218947",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at december 31 2016",
        "1218947",
        "-2471 ( 2471 )",
        "1216476"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "376832",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at december 29 2013",
        "376832",
        "2014",
        "376832"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "shares",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1218947",
        "source_pointer": "/table/10/1",
        "quote": "1218947"
      },
      {
        "value": "376832",
        "source_pointer": "/table/1/3",
        "quote": "376832"
      }
    ]
  },
  "executed_release_value": "842115",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/10/1",
      "referenced_text": "1218947",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at december 31 2016",
        "1218947",
        "-2471 ( 2471 )",
        "1216476"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/3",
      "referenced_text": "376832",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at december 29 2013",
        "376832",
        "2014",
        "376832"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.87 | 0.85 | 0.86 | [state](model-inputs/finqa-train-444-swap-original-A.json) |
| original | B | 0.86 | 0.88 | 0.87 | [state](model-inputs/finqa-train-444-swap-original-B.json) |
| explicit_column | A | 0.88 | 0.9 | 0.89 | [state](model-inputs/finqa-train-444-swap-explicit_column-A.json) |
| explicit_column | B | 0.59 | 0.53 | 0.56 | [state](model-inputs/finqa-train-444-swap-explicit_column-B.json) |

## case-04 / finqa-train:4440

as of december 31 , 2013 , what is the value of securities remaining available for future issuance

Requested unit: USD. Source page: `HII/2013/page_127.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Both cite remaining-available shares times the tabled WA option price. X takes remaining-available from the approved-plans row and Y from the total row; the not-approved row is nil, so those two cells are the same total.

### Source pre-text

[0] equity compensation plan information the following table presents the equity securities available for issuance under our equity compensation plans as of december 31 , 2013 .

[1] equity compensation plan information plan category number of securities to be issued upon exercise of outstanding options , warrants and rights ( 1 ) weighted-average exercise price of outstanding options , warrants and rights ( 2 ) number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column ( a ) ) ( a ) ( b ) ( c ) equity compensation plans approved by security holders 2956907 $ 35.01 2786760 equity compensation plans not approved by security holders ( 3 ) 2014 2014 2014 .

### Source table (indices preserved)

```json
[
  [
    "plan category",
    "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
    "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
    "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
  ],
  [
    "equity compensation plans approved by security holders",
    "2956907",
    "$ 35.01",
    "2786760"
  ],
  [
    "equity compensation plans not approved by security holders ( 3 )",
    "2014",
    "2014",
    "2014"
  ],
  [
    "total",
    "2956907",
    "$ 35.01",
    "2786760"
  ]
]
```

### Source post-text

[0] ( 1 ) includes grants made under the huntington ingalls industries , inc .

[1] 2012 long-term incentive stock plan ( the "2012 plan" ) , which was approved by our stockholders on may 2 , 2012 , and the huntington ingalls industries , inc .

[2] 2011 long-term incentive stock plan ( the "2011 plan" ) , which was approved by the sole stockholder of hii prior to its spin-off from northrop grumman corporation .

[3] of these shares , 818723 were subject to stock options , 1002217 were subject to outstanding restricted performance stock rights , 602400 were restricted stock rights , and 63022 were stock rights granted under the 2011 plan .

[4] in addition , this number includes 24428 stock rights and 446117 restricted performance stock rights granted under the 2012 plan , assuming target performance achievement .

[5] ( 2 ) this is the weighted average exercise price of the 818723 outstanding stock options only .

[6] ( 3 ) there are no awards made under plans not approved by security holders .

[7] item 13 .

[8] certain relationships and related transactions , and director independence information as to certain relationships and related transactions and director independence will be incorporated herein by reference to the proxy statement for our 2014 annual meeting of stockholders to be filed within 120 days after the end of the company 2019s fiscal year .

[9] item 14 .

[10] principal accountant fees and services information as to principal accountant fees and services will be incorporated herein by reference to the proxy statement for our 2014 annual meeting of stockholders to be filed within 120 days after the end of the company 2019s fiscal year. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2786760",
        "source_pointer": "/table/3/3",
        "quote": "2786760"
      },
      {
        "value": "35.01",
        "source_pointer": "/table/3/2",
        "quote": "$ 35.01"
      }
    ]
  },
  "executed_release_value": "97564467.6",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/3",
      "referenced_text": "2786760",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "total",
        "2956907",
        "$ 35.01",
        "2786760"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/2",
      "referenced_text": "$ 35.01",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "total",
        "2956907",
        "$ 35.01",
        "2786760"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2786760",
        "source_pointer": "/table/1/3",
        "quote": "2786760"
      },
      {
        "value": "35.01",
        "source_pointer": "/table/3/2",
        "quote": "$ 35.01"
      }
    ]
  },
  "executed_release_value": "97564467.6",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/3",
      "referenced_text": "2786760",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "equity compensation plans approved by security holders",
        "2956907",
        "$ 35.01",
        "2786760"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/2",
      "referenced_text": "$ 35.01",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "total",
        "2956907",
        "$ 35.01",
        "2786760"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.67 | 0.69 | 0.68 | [state](model-inputs/finqa-train-4440-swap-original-A.json) |
| original | B | 0.72 | 0.69 | 0.705 | [state](model-inputs/finqa-train-4440-swap-original-B.json) |
| explicit_column | A | 0.68 | 0.66 | 0.67 | [state](model-inputs/finqa-train-4440-swap-explicit_column-A.json) |
| explicit_column | B | 0.68 | 0.67 | 0.675 | [state](model-inputs/finqa-train-4440-swap-explicit_column-B.json) |

## case-05 / finqa-train:3921

what is the unrealized gain pre-tex for bm&fbovespa?

Requested unit: millions of USD. Source page: `CME/2012/page_73.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Pre-tax unrealized gain is fair value minus cost. X uses carrying value 690.6 and Y uses fair value 690.6; the table carries the BM&FBovespa stake at fair value, so the two cells are the same measurement.

### Source pre-text

[0] subject to fluctuation and , consequently , the amount realized in the subsequent sale of an investment may differ significantly from its current reported value .

[1] fluctuations in the market price of a security may result from perceived changes in the underlying economic characteristics of the issuer , the relative price of alternative investments and general market conditions .

[2] the table below summarizes equity investments that are subject to equity price fluctuations at december 31 , 2012 .

[3] equity investments are included in other assets in our consolidated balance sheets .

[4] ( in millions ) carrying unrealized net of tax .

### Source table (indices preserved)

```json
[
  [
    "( in millions )",
    "costbasis",
    "fairvalue",
    "carryingvalue",
    "unrealizedgainnet of tax"
  ],
  [
    "bm&fbovespa s.a .",
    "$ 262.9",
    "$ 690.6",
    "$ 690.6",
    "$ 271.4"
  ],
  [
    "bolsa mexicana de valores s.a.b . de c.v .",
    "17.3",
    "29.3",
    "29.3",
    "7.6"
  ],
  [
    "imarex asa",
    "2014",
    "1.8",
    "1.8",
    "1.1"
  ]
]
```

### Source post-text

[0] we do not currently hedge against equity price risk .

[1] equity investments are assessed for other-than- temporary impairment on a quarterly basis. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "690.6",
        "source_pointer": "/table/1/2",
        "quote": "$ 690.6"
      },
      {
        "value": "262.9",
        "source_pointer": "/table/1/1",
        "quote": "$ 262.9"
      }
    ]
  },
  "executed_release_value": "427.7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 690.6",
      "table_header": [
        "( in millions )",
        "costbasis",
        "fairvalue",
        "carryingvalue",
        "unrealizedgainnet of tax"
      ],
      "table_row": [
        "bm&fbovespa s.a .",
        "$ 262.9",
        "$ 690.6",
        "$ 690.6",
        "$ 271.4"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 262.9",
      "table_header": [
        "( in millions )",
        "costbasis",
        "fairvalue",
        "carryingvalue",
        "unrealizedgainnet of tax"
      ],
      "table_row": [
        "bm&fbovespa s.a .",
        "$ 262.9",
        "$ 690.6",
        "$ 690.6",
        "$ 271.4"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "690.6",
        "source_pointer": "/table/1/3",
        "quote": "$ 690.6"
      },
      {
        "value": "262.9",
        "source_pointer": "/table/1/1",
        "quote": "$ 262.9"
      }
    ]
  },
  "executed_release_value": "427.7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/3",
      "referenced_text": "$ 690.6",
      "table_header": [
        "( in millions )",
        "costbasis",
        "fairvalue",
        "carryingvalue",
        "unrealizedgainnet of tax"
      ],
      "table_row": [
        "bm&fbovespa s.a .",
        "$ 262.9",
        "$ 690.6",
        "$ 690.6",
        "$ 271.4"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 262.9",
      "table_header": [
        "( in millions )",
        "costbasis",
        "fairvalue",
        "carryingvalue",
        "unrealizedgainnet of tax"
      ],
      "table_row": [
        "bm&fbovespa s.a .",
        "$ 262.9",
        "$ 690.6",
        "$ 690.6",
        "$ 271.4"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.89 | 0.86 | 0.875 | [state](model-inputs/finqa-train-3921-swap-original-A.json) |
| original | B | 0.89 | 0.91 | 0.90 | [state](model-inputs/finqa-train-3921-swap-original-B.json) |
| explicit_column | A | 0.9 | 0.9 | 0.9 | [state](model-inputs/finqa-train-3921-swap-explicit_column-A.json) |
| explicit_column | B | 0.88 | 0.87 | 0.875 | [state](model-inputs/finqa-train-3921-swap-explicit_column-B.json) |

## case-06 / finqa-train:2569

what was the total value of progresso before the impairment charge?

Requested unit: millions of USD. Source page: `GIS/2019/page_38.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Both add Progresso's impairment to a 330.0 fair-value cell. Y uses Progresso's own FV; X uses the total FV column, whose only non-dash component is Progresso.

### Source pre-text

[0] valuation of long-lived assets we estimate the useful lives of long-lived assets and make estimates concerning undiscounted cash flows to review for impairment whenever events or changes in circumstances indicate that the carrying amount of an asset ( or asset group ) may not be recoverable .

[1] fair value is measured using discounted cash flows or independent appraisals , as appropriate .

[2] intangible assets goodwill and other indefinite-lived intangible assets are not subject to amortization and are tested for impairment annually and whenever events or changes in circumstances indicate that impairment may have occurred .

[3] our estimates of fair value for goodwill impairment testing are determined based on a discounted cash flow model .

[4] we use inputs from our long-range planning process to determine growth rates for sales and profits .

[5] we also make estimates of discount rates , perpetuity growth assumptions , market comparables , and other factors .

[6] we evaluate the useful lives of our other intangible assets , mainly brands , to determine if they are finite or indefinite-lived .

[7] reaching a determination on useful life requires significant judgments and assumptions regarding the future effects of obsolescence , demand , competition , other economic factors ( such as the stability of the industry , known technological advances , legislative action that results in an uncertain or changing regulatory environment , and expected changes in distribution channels ) , the level of required maintenance expenditures , and the expected lives of other related groups of assets .

[8] intangible assets that are deemed to have definite lives are amortized on a straight-line basis , over their useful lives , generally ranging from 4 to 30 years .

[9] our estimate of the fair value of our brand assets is based on a discounted cash flow model using inputs which include projected revenues from our long-range plan , assumed royalty rates that could be payable if we did not own the brands , and a discount rate .

[10] as of may 26 , 2019 , we had $ 20.6 billion of goodwill and indefinite-lived intangible assets .

[11] while we currently believe that the fair value of each intangible exceeds its carrying value and that those intangibles so classified will contribute indefinitely to our cash flows , materially different assumptions regarding future performance of our businesses or a different weighted-average cost of capital could result in material impairment losses and amortization expense .

[12] we performed our fiscal 2019 assessment of our intangible assets as of the first day of the second quarter of fiscal 2019 .

[13] as a result of lower sales projections in our long-range plans for the businesses supporting the progresso , food should taste good , and mountain high brand intangible assets , we recorded the following impairment charges : in millions impairment charge fair value nov .

[14] 25 , 2018 progresso $ 132.1 $ 330.0 food should taste good 45.1 - mountain high 15.4 - .

### Source table (indices preserved)

```json
[
  [
    "in millions",
    "impairment charge",
    "fair value as of nov . 25 2018"
  ],
  [
    "progresso",
    "$ 132.1",
    "$ 330.0"
  ],
  [
    "food should taste good",
    "45.1",
    "-"
  ],
  [
    "mountain high",
    "15.4",
    "-"
  ],
  [
    "total",
    "$ 192.6",
    "$ 330.0"
  ]
]
```

### Source post-text

[0] significant assumptions used in that assessment included our long-range cash flow projections for the businesses , royalty rates , weighted-average cost of capital rates , and tax rates. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "132.1",
        "source_pointer": "/table/1/1",
        "quote": "$ 132.1"
      },
      {
        "value": "330.0",
        "source_pointer": "/table/1/2",
        "quote": "$ 330.0"
      }
    ]
  },
  "executed_release_value": "462.1",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 132.1",
      "table_header": [
        "in millions",
        "impairment charge",
        "fair value as of nov . 25 2018"
      ],
      "table_row": [
        "progresso",
        "$ 132.1",
        "$ 330.0"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 330.0",
      "table_header": [
        "in millions",
        "impairment charge",
        "fair value as of nov . 25 2018"
      ],
      "table_row": [
        "progresso",
        "$ 132.1",
        "$ 330.0"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "132.1",
        "source_pointer": "/table/1/1",
        "quote": "$ 132.1"
      },
      {
        "value": "330.0",
        "source_pointer": "/table/4/2",
        "quote": "$ 330.0"
      }
    ]
  },
  "executed_release_value": "462.1",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 132.1",
      "table_header": [
        "in millions",
        "impairment charge",
        "fair value as of nov . 25 2018"
      ],
      "table_row": [
        "progresso",
        "$ 132.1",
        "$ 330.0"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/4/2",
      "referenced_text": "$ 330.0",
      "table_header": [
        "in millions",
        "impairment charge",
        "fair value as of nov . 25 2018"
      ],
      "table_row": [
        "total",
        "$ 192.6",
        "$ 330.0"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.63 | 0.59 | 0.61 | [state](model-inputs/finqa-train-2569-swap-original-A.json) |
| original | B | 0.53 | 0.56 | 0.545 | [state](model-inputs/finqa-train-2569-swap-original-B.json) |
| explicit_column | A | 0.48 | 0.51 | 0.495 | [state](model-inputs/finqa-train-2569-swap-explicit_column-A.json) |
| explicit_column | B | 0.46 | 0.52 | 0.49 | [state](model-inputs/finqa-train-2569-swap-explicit_column-B.json) |

## case-07 / finqa-train:3173

what was the 2012 return on o 2019reilly automotive inc . stock?\\n

Requested unit: USD per initial 100 USD invested. Source page: `ORLY/2016/page_29.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=A, Y=B.

Returned rationale: X uses O'Reilly's 2012 and 2011 $100-indexed values. Y replaces the 2011 O'Reilly base with the S&P 500 Retail Index 2011 base of 100, a different series.

### Source pre-text

[0] stock performance graph : the graph below shows the cumulative total shareholder return assuming the investment of $ 100 , on december 31 , 2011 , and the reinvestment of dividends thereafter , if any , in the company 2019s common stock versus the standard and poor 2019s s&p 500 retail index ( 201cs&p 500 retail index 201d ) and the standard and poor 2019s s&p 500 index ( 201cs&p 500 201d ) . .

### Source table (indices preserved)

```json
[
  [
    "company/index",
    "december 31 , 2011",
    "december 31 , 2012",
    "december 31 , 2013",
    "december 31 , 2014",
    "december 31 , 2015",
    "december 31 , 2016"
  ],
  [
    "o 2019reilly automotive inc .",
    "$ 100",
    "$ 112",
    "$ 161",
    "$ 241",
    "$ 317",
    "$ 348"
  ],
  [
    "s&p 500 retail index",
    "100",
    "125",
    "180",
    "197",
    "245",
    "257"
  ],
  [
    "s&p 500",
    "$ 100",
    "$ 113",
    "$ 147",
    "$ 164",
    "$ 163",
    "$ 178"
  ]
]
```

### Source post-text

[0] .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per initial 100 USD invested",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "112",
        "source_pointer": "/table/1/2",
        "quote": "$ 112"
      },
      {
        "value": "100",
        "source_pointer": "/table/1/1",
        "quote": "$ 100"
      }
    ]
  },
  "executed_release_value": "12",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 112",
      "table_header": [
        "company/index",
        "december 31 , 2011",
        "december 31 , 2012",
        "december 31 , 2013",
        "december 31 , 2014",
        "december 31 , 2015",
        "december 31 , 2016"
      ],
      "table_row": [
        "o 2019reilly automotive inc .",
        "$ 100",
        "$ 112",
        "$ 161",
        "$ 241",
        "$ 317",
        "$ 348"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 100",
      "table_header": [
        "company/index",
        "december 31 , 2011",
        "december 31 , 2012",
        "december 31 , 2013",
        "december 31 , 2014",
        "december 31 , 2015",
        "december 31 , 2016"
      ],
      "table_row": [
        "o 2019reilly automotive inc .",
        "$ 100",
        "$ 112",
        "$ 161",
        "$ 241",
        "$ 317",
        "$ 348"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per initial 100 USD invested",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "112",
        "source_pointer": "/table/1/2",
        "quote": "$ 112"
      },
      {
        "value": "100",
        "source_pointer": "/table/2/1",
        "quote": "100"
      }
    ]
  },
  "executed_release_value": "12",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 112",
      "table_header": [
        "company/index",
        "december 31 , 2011",
        "december 31 , 2012",
        "december 31 , 2013",
        "december 31 , 2014",
        "december 31 , 2015",
        "december 31 , 2016"
      ],
      "table_row": [
        "o 2019reilly automotive inc .",
        "$ 100",
        "$ 112",
        "$ 161",
        "$ 241",
        "$ 317",
        "$ 348"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "100",
      "table_header": [
        "company/index",
        "december 31 , 2011",
        "december 31 , 2012",
        "december 31 , 2013",
        "december 31 , 2014",
        "december 31 , 2015",
        "december 31 , 2016"
      ],
      "table_row": [
        "s&p 500 retail index",
        "100",
        "125",
        "180",
        "197",
        "245",
        "257"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.91 | 0.91 | 0.91 | [state](model-inputs/finqa-train-3173-swap-original-A.json) |
| original | B | 0.34 | 0.39 | 0.365 | [state](model-inputs/finqa-train-3173-swap-original-B.json) |
| explicit_column | A | 0.93 | 0.92 | 0.925 | [state](model-inputs/finqa-train-3173-swap-explicit_column-A.json) |
| explicit_column | B | 0.39 | 0.33 | 0.36 | [state](model-inputs/finqa-train-3173-swap-explicit_column-B.json) |

## case-08 / finqa-train:4079

what was the five year return on ball corporation stock , in dollars per share?

Requested unit: USD per initial 100 USD invested. Source page: `BLL/2011/page_29.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=A, Y=B.

Returned rationale: X uses Ball's 2011 and 2006 $100-indexed values. Y replaces the 2006 Ball base with the Dow Jones containers index 2006 base of 100.00.

### Source pre-text

[0] shareholder return performance the line graph below compares the annual percentage change in ball corporation fffds cumulative total shareholder return on its common stock with the cumulative total return of the dow jones containers & packaging index and the s&p composite 500 stock index for the five-year period ended december 31 , 2011 .

[1] it assumes $ 100 was invested on december 31 , 2006 , and that all dividends were reinvested .

[2] the dow jones containers & packaging index total return has been weighted by market capitalization .

[3] total return to stockholders ( assumes $ 100 investment on 12/31/06 ) total return analysis .

### Source table (indices preserved)

```json
[
  [
    "",
    "12/31/2006",
    "12/31/2007",
    "12/31/2008",
    "12/31/2009",
    "12/31/2010",
    "12/31/2011"
  ],
  [
    "ball corporation",
    "$ 100.00",
    "$ 104.05",
    "$ 97.04",
    "$ 121.73",
    "$ 161.39",
    "$ 170.70"
  ],
  [
    "dj us containers & packaging",
    "$ 100.00",
    "$ 106.73",
    "$ 66.91",
    "$ 93.98",
    "$ 110.23",
    "$ 110.39"
  ],
  [
    "s&p 500",
    "$ 100.00",
    "$ 105.49",
    "$ 66.46",
    "$ 84.05",
    "$ 96.71",
    "$ 98.75"
  ]
]
```

### Source post-text

[0] copyright a9 2012 standard & poor fffds , a division of the mcgraw-hill companies inc .

[1] all rights reserved .

[2] ( www.researchdatagroup.com/s&p.htm ) copyright a9 2012 dow jones & company .

[3] all rights reserved. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per initial 100 USD invested",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "170.70",
        "source_pointer": "/table/1/6",
        "quote": "$ 170.70"
      },
      {
        "value": "100.00",
        "source_pointer": "/table/1/1",
        "quote": "$ 100.00"
      }
    ]
  },
  "executed_release_value": "70.70",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/6",
      "referenced_text": "$ 170.70",
      "table_header": [
        "",
        "12/31/2006",
        "12/31/2007",
        "12/31/2008",
        "12/31/2009",
        "12/31/2010",
        "12/31/2011"
      ],
      "table_row": [
        "ball corporation",
        "$ 100.00",
        "$ 104.05",
        "$ 97.04",
        "$ 121.73",
        "$ 161.39",
        "$ 170.70"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 100.00",
      "table_header": [
        "",
        "12/31/2006",
        "12/31/2007",
        "12/31/2008",
        "12/31/2009",
        "12/31/2010",
        "12/31/2011"
      ],
      "table_row": [
        "ball corporation",
        "$ 100.00",
        "$ 104.05",
        "$ 97.04",
        "$ 121.73",
        "$ 161.39",
        "$ 170.70"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per initial 100 USD invested",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "170.70",
        "source_pointer": "/table/1/6",
        "quote": "$ 170.70"
      },
      {
        "value": "100.00",
        "source_pointer": "/table/2/1",
        "quote": "$ 100.00"
      }
    ]
  },
  "executed_release_value": "70.70",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/6",
      "referenced_text": "$ 170.70",
      "table_header": [
        "",
        "12/31/2006",
        "12/31/2007",
        "12/31/2008",
        "12/31/2009",
        "12/31/2010",
        "12/31/2011"
      ],
      "table_row": [
        "ball corporation",
        "$ 100.00",
        "$ 104.05",
        "$ 97.04",
        "$ 121.73",
        "$ 161.39",
        "$ 170.70"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "$ 100.00",
      "table_header": [
        "",
        "12/31/2006",
        "12/31/2007",
        "12/31/2008",
        "12/31/2009",
        "12/31/2010",
        "12/31/2011"
      ],
      "table_row": [
        "dj us containers & packaging",
        "$ 100.00",
        "$ 106.73",
        "$ 66.91",
        "$ 93.98",
        "$ 110.23",
        "$ 110.39"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.93 | 0.93 | 0.93 | [state](model-inputs/finqa-train-4079-swap-original-A.json) |
| original | B | 0.33 | 0.32 | 0.325 | [state](model-inputs/finqa-train-4079-swap-original-B.json) |
| explicit_column | A | 0.93 | 0.93 | 0.93 | [state](model-inputs/finqa-train-4079-swap-explicit_column-A.json) |
| explicit_column | B | 0.27 | 0.26 | 0.265 | [state](model-inputs/finqa-train-4079-swap-explicit_column-B.json) |

## case-09 / finqa-train:3521

what is the difference between the weighted average useful lives of trademarks and patents , in number of years?\\n

Requested unit: years. Source page: `ALLE/2015/page_81.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Y pairs trademarks 25 with completed technology/patents 10. X takes the 25 from the 'other' row, a different intangible class that happens to share the same life.

### Source pre-text

[0] table of contents recoverability of goodwill is measured at the reporting unit level and begins with a qualitative assessment to determine if it is more likely than not that the fair value of each reporting unit is less than its carrying amount as a basis for determining whether it is necessary to perform the two-step goodwill impairment test prescribed by gaap .

[1] for those reporting units where it is required , the first step compares the carrying amount of the reporting unit to its estimated fair value .

[2] if the estimated fair value of a reporting unit exceeds its carrying amount , goodwill of the reporting unit is not impaired and the second step of the impairment test is not necessary .

[3] to the extent that the carrying value of the reporting unit exceeds its estimated fair value , a second step is performed , wherein the reporting unit's carrying value of goodwill is compared to the implied fair value of goodwill .

[4] to the extent that the carrying value exceeds the implied fair value , impairment exists and must be recognized .

[5] the calculation of estimated fair value is based on two valuation techniques , a discounted cash flow model ( income approach ) and a market adjusted multiple of earnings and revenues ( market approach ) , with each method being weighted in the calculation .

[6] the implied fair value of goodwill is determined in the same manner as the amount of goodwill recognized in a business combination .

[7] the estimated fair value of the reporting unit is allocated to all of the assets and liabilities of the reporting unit ( including any unrecognized intangible assets ) as if the reporting unit had been acquired in a business combination and the fair value of the reporting unit , as determined in the first step of the goodwill impairment test , was the price paid to acquire that reporting unit .

[8] recoverability of other intangible assets with indefinite useful lives ( i.e .

[9] trademarks ) is determined on a relief from royalty methodology ( income approach ) , which is based on the implied royalty paid , at an appropriate discount rate , to license the use of an asset rather than owning the asset .

[10] the present value of the after-tax cost savings ( i.e .

[11] royalty relief ) indicates the estimated fair value of the asset .

[12] any excess of the carrying value over the estimated fair value is recognized as an impairment loss equal to that excess .

[13] intangible assets such as patents , customer-related intangible assets and other intangible assets with finite useful lives are amortized on a straight-line basis over their estimated economic lives .

[14] the weighted-average useful lives approximate the following: .

### Source table (indices preserved)

```json
[
  [
    "customer relationships",
    "25",
    "years"
  ],
  [
    "trademarks",
    "25",
    "years"
  ],
  [
    "completed technology/patents",
    "10",
    "years"
  ],
  [
    "other",
    "25",
    "years"
  ]
]
```

### Source post-text

[0] recoverability of intangible assets with finite useful lives is assessed in the same manner as property , plant and equipment as described above .

[1] income taxes : for purposes of the company 2019s consolidated financial statements for periods prior to the spin-off , income tax expense has been recorded as if the company filed tax returns on a stand-alone basis separate from ingersoll rand .

[2] this separate return methodology applies the accounting guidance for income taxes to the stand-alone financial statements as if the company was a stand-alone enterprise for the periods prior to the spin-off .

[3] therefore , cash tax payments and items of current and deferred taxes may not be reflective of the company 2019s actual tax balances prior to or subsequent to the spin-off .

[4] cash paid for income taxes for the year ended december 31 , 2015 was $ 80.6 million .

[5] the income tax accounts reflected in the consolidated balance sheets as of december 31 , 2015 and 2014 include income taxes payable and deferred taxes allocated to the company at the time of the spin-off .

[6] the calculation of the company 2019s income taxes involves considerable judgment and the use of both estimates and allocations .

[7] deferred tax assets and liabilities are determined based on temporary differences between financial reporting and tax bases of assets and liabilities , applying enacted tax rates expected to be in effect for the year in which the differences are expected to reverse .

[8] the company recognizes future tax benefits , such as net operating losses and tax credits , to the extent that realizing these benefits is considered in its judgment to be more likely than not .

[9] the company regularly reviews the recoverability of its deferred tax assets considering its historic profitability , projected future taxable income , timing of the reversals of existing temporary differences and the feasibility of its tax planning strategies .

[10] where appropriate , the company records a valuation allowance with respect to a future tax benefit .

[11] product warranties : standard product warranty accruals are recorded at the time of sale and are estimated based upon product warranty terms and historical experience .

[12] the company assesses the adequacy of its liabilities and will make adjustments as necessary based on known or anticipated warranty claims , or as new information becomes available. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "25",
        "source_pointer": "/table/1/1",
        "quote": "25"
      },
      {
        "value": "10",
        "source_pointer": "/table/2/1",
        "quote": "10"
      }
    ]
  },
  "executed_release_value": "15",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "25",
      "table_header": [
        "customer relationships",
        "25",
        "years"
      ],
      "table_row": [
        "trademarks",
        "25",
        "years"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "10",
      "table_header": [
        "customer relationships",
        "25",
        "years"
      ],
      "table_row": [
        "completed technology/patents",
        "10",
        "years"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "25",
        "source_pointer": "/table/3/1",
        "quote": "25"
      },
      {
        "value": "10",
        "source_pointer": "/table/2/1",
        "quote": "10"
      }
    ]
  },
  "executed_release_value": "15",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/1",
      "referenced_text": "25",
      "table_header": [
        "customer relationships",
        "25",
        "years"
      ],
      "table_row": [
        "other",
        "25",
        "years"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "10",
      "table_header": [
        "customer relationships",
        "25",
        "years"
      ],
      "table_row": [
        "completed technology/patents",
        "10",
        "years"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.81 | 0.8 | 0.805 | [state](model-inputs/finqa-train-3521-swap-original-A.json) |
| original | B | 0.36 | 0.25 | 0.305 | [state](model-inputs/finqa-train-3521-swap-original-B.json) |
| explicit_column | A | 0.81 | 0.78 | 0.795 | [state](model-inputs/finqa-train-3521-swap-explicit_column-A.json) |
| explicit_column | B | 0.34 | 0.37 | 0.355 | [state](model-inputs/finqa-train-3521-swap-explicit_column-B.json) |

## case-10 / finqa-train:1960

what is the net increase in the balance of allowance for doubtful accounts receivable during 2015?

Requested unit: thousands of USD. Source page: `AAP/2016/page_96.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Both use 16152 and 13295 from the year labeled January 3, 2015. X cites that year's ending and beginning balances; Y cites the next year's beginning balance, which is the same 16152 ending stock.

### Source pre-text

[0] advance auto parts , inc .

[1] schedule ii - valuation and qualifying accounts ( in thousands ) allowance for doubtful accounts receivable : balance at beginning of period charges to expenses deductions balance at end of period january 3 , 2015 $ 13295 $ 17182 $ ( 14325 ) ( 1 ) $ 16152 january 2 , 2016 16152 22067 ( 12461 ) ( 1 ) 25758 december 31 , 2016 25758 24597 ( 21191 ) ( 1 ) 29164 ( 1 ) accounts written off during the period .

[2] these amounts did not impact the company 2019s statement of operations for any year presented .

[3] note : other valuation and qualifying accounts have not been reported in this schedule because they are either not applicable or because the information has been included elsewhere in this report. .

### Source table (indices preserved)

```json
[
  [
    "allowance for doubtful accounts receivable:",
    "balance atbeginningof period",
    "charges toexpenses",
    "deductions",
    "",
    "balance atend ofperiod"
  ],
  [
    "january 3 2015",
    "$ 13295",
    "$ 17182",
    "$ -14325 ( 14325 )",
    "-1 ( 1 )",
    "$ 16152"
  ],
  [
    "january 2 2016",
    "16152",
    "22067",
    "-12461 ( 12461 )",
    "-1 ( 1 )",
    "25758"
  ],
  [
    "december 31 2016",
    "25758",
    "24597",
    "-21191 ( 21191 )",
    "-1 ( 1 )",
    "29164"
  ]
]
```

### Source post-text

[0] advance auto parts , inc .

[1] schedule ii - valuation and qualifying accounts ( in thousands ) allowance for doubtful accounts receivable : balance at beginning of period charges to expenses deductions balance at end of period january 3 , 2015 $ 13295 $ 17182 $ ( 14325 ) ( 1 ) $ 16152 january 2 , 2016 16152 22067 ( 12461 ) ( 1 ) 25758 december 31 , 2016 25758 24597 ( 21191 ) ( 1 ) 29164 ( 1 ) accounts written off during the period .

[2] these amounts did not impact the company 2019s statement of operations for any year presented .

[3] note : other valuation and qualifying accounts have not been reported in this schedule because they are either not applicable or because the information has been included elsewhere in this report. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "thousands of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "16152",
        "source_pointer": "/table/2/1",
        "quote": "16152"
      },
      {
        "value": "13295",
        "source_pointer": "/table/1/1",
        "quote": "$ 13295"
      }
    ]
  },
  "executed_release_value": "2857",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/1",
      "referenced_text": "16152",
      "table_header": [
        "allowance for doubtful accounts receivable:",
        "balance atbeginningof period",
        "charges toexpenses",
        "deductions",
        "",
        "balance atend ofperiod"
      ],
      "table_row": [
        "january 2 2016",
        "16152",
        "22067",
        "-12461 ( 12461 )",
        "-1 ( 1 )",
        "25758"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 13295",
      "table_header": [
        "allowance for doubtful accounts receivable:",
        "balance atbeginningof period",
        "charges toexpenses",
        "deductions",
        "",
        "balance atend ofperiod"
      ],
      "table_row": [
        "january 3 2015",
        "$ 13295",
        "$ 17182",
        "$ -14325 ( 14325 )",
        "-1 ( 1 )",
        "$ 16152"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "thousands of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "16152",
        "source_pointer": "/table/1/5",
        "quote": "$ 16152"
      },
      {
        "value": "13295",
        "source_pointer": "/table/1/1",
        "quote": "$ 13295"
      }
    ]
  },
  "executed_release_value": "2857",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/5",
      "referenced_text": "$ 16152",
      "table_header": [
        "allowance for doubtful accounts receivable:",
        "balance atbeginningof period",
        "charges toexpenses",
        "deductions",
        "",
        "balance atend ofperiod"
      ],
      "table_row": [
        "january 3 2015",
        "$ 13295",
        "$ 17182",
        "$ -14325 ( 14325 )",
        "-1 ( 1 )",
        "$ 16152"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 13295",
      "table_header": [
        "allowance for doubtful accounts receivable:",
        "balance atbeginningof period",
        "charges toexpenses",
        "deductions",
        "",
        "balance atend ofperiod"
      ],
      "table_row": [
        "january 3 2015",
        "$ 13295",
        "$ 17182",
        "$ -14325 ( 14325 )",
        "-1 ( 1 )",
        "$ 16152"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.72 | 0.71 | 0.715 | [state](model-inputs/finqa-train-1960-swap-original-A.json) |
| original | B | 0.9 | 0.88 | 0.89 | [state](model-inputs/finqa-train-1960-swap-original-B.json) |
| explicit_column | A | 0.6 | 0.67 | 0.635 | [state](model-inputs/finqa-train-1960-swap-explicit_column-A.json) |
| explicit_column | B | 0.94 | 0.95 | 0.945 | [state](model-inputs/finqa-train-1960-swap-explicit_column-B.json) |

## case-11 / finqa-train:5964

what is the range of market performance for the s&p 500 index from 2013-2018?

Requested unit: index points per initial 100 invested. Source page: `TFX/2018/page_47.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=A, Y=B.

Returned rationale: X takes the S&P 500 2013-2018 high (2017=157) and the 2013 base of 100. Y replaces the S&P 2013 base with Teleflex's 2013 base of 100.

### Source pre-text

[0] part a0ii item a05 .

[1] market for registrant 2019s common equity , related stockholder matters and issuer purchases of equity securities our common stock is listed on the new york stock exchange under the symbol 201ctfx . 201d as of february 19 , 2019 , we had 473 holders of record of our common stock .

[2] a substantially greater number of holders of our common stock are beneficial owners whose shares are held by brokers and other financial institutions for the accounts of beneficial owners .

[3] stock performance graph the following graph provides a comparison of five year cumulative total stockholder returns of teleflex common stock , the standard a0& poor 2019s ( s&p ) 500 stock index and the s&p 500 healthcare equipment & supply index .

[4] the annual changes for the five-year period shown on the graph are based on the assumption that $ 100 had been invested in teleflex common stock and each index on december a031 , 2013 and that all dividends were reinvested .

[5] market performance .

### Source table (indices preserved)

```json
[
  [
    "company / index",
    "2013",
    "2014",
    "2015",
    "2016",
    "2017",
    "2018"
  ],
  [
    "teleflex incorporated",
    "100",
    "124",
    "143",
    "177",
    "275",
    "288"
  ],
  [
    "s&p 500 index",
    "100",
    "114",
    "115",
    "129",
    "157",
    "150"
  ],
  [
    "s&p 500 healthcare equipment & supply index",
    "100",
    "126",
    "134",
    "142",
    "186",
    "213"
  ]
]
```

### Source post-text

[0] s&p 500 healthcare equipment & supply index 100 126 134 142 186 213 .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "index points per initial 100 invested",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "157",
        "source_pointer": "/table/2/5",
        "quote": "157"
      },
      {
        "value": "100",
        "source_pointer": "/table/2/1",
        "quote": "100"
      }
    ]
  },
  "executed_release_value": "57",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/5",
      "referenced_text": "157",
      "table_header": [
        "company / index",
        "2013",
        "2014",
        "2015",
        "2016",
        "2017",
        "2018"
      ],
      "table_row": [
        "s&p 500 index",
        "100",
        "114",
        "115",
        "129",
        "157",
        "150"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "100",
      "table_header": [
        "company / index",
        "2013",
        "2014",
        "2015",
        "2016",
        "2017",
        "2018"
      ],
      "table_row": [
        "s&p 500 index",
        "100",
        "114",
        "115",
        "129",
        "157",
        "150"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "index points per initial 100 invested",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "157",
        "source_pointer": "/table/2/5",
        "quote": "157"
      },
      {
        "value": "100",
        "source_pointer": "/table/1/1",
        "quote": "100"
      }
    ]
  },
  "executed_release_value": "57",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/5",
      "referenced_text": "157",
      "table_header": [
        "company / index",
        "2013",
        "2014",
        "2015",
        "2016",
        "2017",
        "2018"
      ],
      "table_row": [
        "s&p 500 index",
        "100",
        "114",
        "115",
        "129",
        "157",
        "150"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "100",
      "table_header": [
        "company / index",
        "2013",
        "2014",
        "2015",
        "2016",
        "2017",
        "2018"
      ],
      "table_row": [
        "teleflex incorporated",
        "100",
        "124",
        "143",
        "177",
        "275",
        "288"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.49 | 0.49 | 0.49 | [state](model-inputs/finqa-train-5964-swap-original-A.json) |
| original | B | 0.3 | 0.27 | 0.285 | [state](model-inputs/finqa-train-5964-swap-original-B.json) |
| explicit_column | A | 0.35 | 0.35 | 0.35 | [state](model-inputs/finqa-train-5964-swap-explicit_column-A.json) |
| explicit_column | B | 0.13 | 0.15 | 0.14 | [state](model-inputs/finqa-train-5964-swap-explicit_column-B.json) |

## case-12 / finqa-train:4033

what is the total cash received from the sales of common stock during the 4th quarter of 2013?

Requested unit: USD. Source page: `SNA/2013/page_33.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=A, Y=B.

Returned rationale: Q4 sales are 5000 shares at $106.32 in the only non-placeholder period (11/24/13-12/28/13). X cites that period's share count; Y cites the total/average share count, which equals that single period.

### Source pre-text

[0] other purchases or sales of equity securities the following chart discloses information regarding shares of snap-on 2019s common stock that were sold by citibank , n.a .

[1] ( 201ccitibank 201d ) during the fourth quarter of 2013 pursuant to a prepaid equity forward transaction agreement ( the 201cagreement 201d ) with citibank that is intended to reduce the impact of market risk associated with the stock-based portion of the company 2019s deferred compensation plans .

[2] the company 2019s stock-based deferred compensation liabilities , which are impacted by changes in the company 2019s stock price , increase as the company 2019s stock price rises and decrease as the company 2019s stock price declines .

[3] pursuant to the agreement , citibank may purchase or sell shares of the company 2019s common stock ( for citibank 2019s account ) in the market or in privately negotiated transactions .

[4] the agreement has no stated expiration date , but the parties expect that each transaction under the agreement will have a term of approximately one year .

[5] the agreement does not provide for snap-on to purchase or repurchase shares .

[6] the following chart discloses information regarding citibank 2019s sales of snap-on common stock during the fourth quarter of 2013 pursuant to the agreement : period shares sold average per share .

### Source table (indices preserved)

```json
[
  [
    "period",
    "shares sold",
    "averagepriceper share"
  ],
  [
    "09/29/13 to 10/26/13",
    "2013",
    "2013"
  ],
  [
    "10/27/13 to 11/23/13",
    "2013",
    "2013"
  ],
  [
    "11/24/13 to 12/28/13",
    "5000",
    "$ 106.32"
  ],
  [
    "total/average",
    "5000",
    "$ 106.32"
  ]
]
```

### Source post-text

[0] 2013 annual report 23 .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "5000",
        "source_pointer": "/table/3/1",
        "quote": "5000"
      },
      {
        "value": "106.32",
        "source_pointer": "/table/3/2",
        "quote": "$ 106.32"
      }
    ]
  },
  "executed_release_value": "531600",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/1",
      "referenced_text": "5000",
      "table_header": [
        "period",
        "shares sold",
        "averagepriceper share"
      ],
      "table_row": [
        "11/24/13 to 12/28/13",
        "5000",
        "$ 106.32"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/2",
      "referenced_text": "$ 106.32",
      "table_header": [
        "period",
        "shares sold",
        "averagepriceper share"
      ],
      "table_row": [
        "11/24/13 to 12/28/13",
        "5000",
        "$ 106.32"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "5000",
        "source_pointer": "/table/4/1",
        "quote": "5000"
      },
      {
        "value": "106.32",
        "source_pointer": "/table/3/2",
        "quote": "$ 106.32"
      }
    ]
  },
  "executed_release_value": "531600",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/1",
      "referenced_text": "5000",
      "table_header": [
        "period",
        "shares sold",
        "averagepriceper share"
      ],
      "table_row": [
        "total/average",
        "5000",
        "$ 106.32"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/2",
      "referenced_text": "$ 106.32",
      "table_header": [
        "period",
        "shares sold",
        "averagepriceper share"
      ],
      "table_row": [
        "11/24/13 to 12/28/13",
        "5000",
        "$ 106.32"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.85 | 0.84 | 0.845 | [state](model-inputs/finqa-train-4033-swap-original-A.json) |
| original | B | 0.88 | 0.88 | 0.88 | [state](model-inputs/finqa-train-4033-swap-original-B.json) |
| explicit_column | A | 0.85 | 0.84 | 0.845 | [state](model-inputs/finqa-train-4033-swap-explicit_column-A.json) |
| explicit_column | B | 0.9 | 0.89 | 0.895 | [state](model-inputs/finqa-train-4033-swap-explicit_column-B.json) |

## case-13 / finqa-train:2973

in 2008 what was the change in the gross unrecognized tax benefits in millions

Requested unit: millions of USD. Source page: `RSG/2008/page_131.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=A, Y=B.

Returned rationale: Both measure 2008 gross unrecognized tax benefits as 611.9 versus 23.2. X uses 2008 beginning balance; Y uses 2007 ending balance, the same opening stock.

### Source pre-text

[0] in july 2006 , the fasb issued fin 48 which clarifies the accounting for income taxes by prescribing the minimum recognition threshold a tax position is required to meet before being recognized in the financial statements .

[1] fin 48 also provides guidance on derecognition , measurement , classification , interest and penalties , accounting in interim periods and transition , and required expanded disclosure with respect to the uncertainty in income taxes .

[2] we adopted the provisions of fin 48 effective january 1 , 2007 .

[3] a reconciliation of the beginning and ending amount of gross unrecognized tax benefits for the years ended december 31 is as follows ( in millions ) : .

### Source table (indices preserved)

```json
[
  [
    "",
    "2008",
    "2007"
  ],
  [
    "balance at beginning of year",
    "$ 23.2",
    "$ 56.4"
  ],
  [
    "additions due to acquisition of allied",
    "582.9",
    "2014"
  ],
  [
    "additions based on tax positions related to current year",
    "10.6",
    "16.3"
  ],
  [
    "reductions for tax positions related to the current year",
    "-5.1 ( 5.1 )",
    "-17.2 ( 17.2 )"
  ],
  [
    "additions for tax positions of prior years",
    "2.0",
    "2.0"
  ],
  [
    "reductions for tax positions of prior years",
    "-1.3 ( 1.3 )",
    "-12.3 ( 12.3 )"
  ],
  [
    "reductions for tax positions resulting from lapse of statute of limitations",
    "-.4 ( .4 )",
    "-.4 ( .4 )"
  ],
  [
    "settlements",
    "2014",
    "-21.6 ( 21.6 )"
  ],
  [
    "balance at end of year",
    "$ 611.9",
    "$ 23.2"
  ]
]
```

### Source post-text

[0] included in the balance at december 31 , 2008 and 2007 are approximately $ 461.0 million and $ 7.7 million , respectively , of unrecognized tax benefits ( net of the federal benefit on state issues ) that , if recognized , would affect the effective income tax rate in future periods .

[1] sfas 141 ( r ) is effective for financial statements issued for fiscal years beginning after december 15 , 2008 .

[2] sfas 141 ( r ) significantly changes the treatment of acquired uncertain tax liabilities .

[3] under sfas 141 , changes in acquired uncertain tax liabilities were recognized through goodwill .

[4] under sfas 141 ( r ) , changes in acquired unrecognized tax liabilities are recognized through the income tax provision .

[5] as of december 31 , 2008 , $ 582.9 million of the $ 611.9 million of unrecognized tax benefits related to tax positions allied had taken prior to the merger .

[6] of the $ 582.9 million of acquired unrecognized benefits , $ 449.6 million , if recognized in the income tax provision , would affect our effective tax rate .

[7] we recognize interest and penalties as incurred within the provision for income taxes in the consolidated statements of income .

[8] related to the unrecognized tax benefits noted above , we accrued penalties of $ .2 million and interest of $ 5.2 million during 2008 , and , in total as of december 31 , 2008 , have recognized a liability for penalties of $ 88.1 million and interest of $ 180.0 million .

[9] during 2007 , we accrued interest of $ .9 million and , in total as of december 31 , 2007 , had recognized a liability for penalties and interest of $ 5.5 million .

[10] gross unrecognized tax benefits that we expect to settle in the following twelve months are in the range of $ 10.0 million to $ 20.0 million .

[11] it is reasonably possible that the amount of unrecognized tax benefits will increase or decrease in the next twelve months .

[12] we and our subsidiaries are subject to income tax in the u.s .

[13] and puerto rico , as well as income tax in multiple state jurisdictions .

[14] we have acquired allied 2019s open tax periods as part of the acquisition .

[15] allied is currently under examination or administrative review by various state and federal taxing authorities for certain tax years , including federal income tax audits for calendar years 2000 through 2006 .

[16] we are also engaged in tax litigation related to our risk management companies which are subsidiaries of allied .

[17] these matters are further discussed below .

[18] we are subject to various federal , foreign , state and local tax rules and regulations .

[19] our compliance with such rules and regulations is periodically audited by tax authorities .

[20] these authorities may challenge the republic services , inc .

[21] and subsidiaries notes to consolidated financial statements %%transmsg*** transmitting job : p14076 pcn : 123000000 ***%%pcmsg|121 |00050|yes|no|03/01/2009 18:23|0|0|page is valid , no graphics -- color : d| .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "611.9",
        "source_pointer": "/table/9/1",
        "quote": "$ 611.9"
      },
      {
        "value": "23.2",
        "source_pointer": "/table/1/1",
        "quote": "$ 23.2"
      }
    ]
  },
  "executed_release_value": "588.7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/9/1",
      "referenced_text": "$ 611.9",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at end of year",
        "$ 611.9",
        "$ 23.2"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 23.2",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at beginning of year",
        "$ 23.2",
        "$ 56.4"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "611.9",
        "source_pointer": "/table/9/1",
        "quote": "$ 611.9"
      },
      {
        "value": "23.2",
        "source_pointer": "/table/9/2",
        "quote": "$ 23.2"
      }
    ]
  },
  "executed_release_value": "588.7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/9/1",
      "referenced_text": "$ 611.9",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at end of year",
        "$ 611.9",
        "$ 23.2"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/9/2",
      "referenced_text": "$ 23.2",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at end of year",
        "$ 611.9",
        "$ 23.2"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.94 | 0.94 | 0.94 | [state](model-inputs/finqa-train-2973-swap-original-A.json) |
| original | B | 0.79 | 0.73 | 0.76 | [state](model-inputs/finqa-train-2973-swap-original-B.json) |
| explicit_column | A | 0.95 | 0.95 | 0.95 | [state](model-inputs/finqa-train-2973-swap-explicit_column-A.json) |
| explicit_column | B | 0.89 | 0.81 | 0.85 | [state](model-inputs/finqa-train-2973-swap-explicit_column-B.json) |

## case-14 / finqa-train:3544

as of december 31 , what was the ratio of the retail brokerage goodwill to the market making goodwill

Requested unit: dimensionless ratio. Source page: `ETFC/2013/page_84.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Market-making goodwill exists only at December 31, 2012. Y ratios 2012 retail to 2012 market making. X uses 2013 retail goodwill, a different date that happens to remain 1791.8, against 2012 market making.

### Source pre-text

[0] individual loan before being modified as a tdr in the discounted cash flow analysis in order to determine that specific loan 2019s expected impairment .

[1] specifically , a loan that has a more severe delinquency history prior to modification will have a higher future default rate in the discounted cash flow analysis than a loan that was not as severely delinquent .

[2] for both of the one- to four-family and home equity loan portfolio segments , the pre- modification delinquency status , the borrower 2019s current credit score and other credit bureau attributes , in addition to each loan 2019s individual default experience and credit characteristics , are incorporated into the calculation of the specific allowance .

[3] a specific allowance is established to the extent that the recorded investment exceeds the discounted cash flows of a tdr with a corresponding charge to provision for loan losses .

[4] the specific allowance for these individually impaired loans represents the forecasted losses over the estimated remaining life of the loan , including the economic concession to the borrower .

[5] effects if actual results differ historic volatility in the credit markets has substantially increased the complexity and uncertainty involved in estimating the losses inherent in the loan portfolio .

[6] in the current market it is difficult to estimate how potential changes in the quantitative and qualitative factors , including the impact of home equity lines of credit converting from interest only to amortizing loans or requiring borrowers to repay the loan in full at the end of the draw period , might impact the allowance for loan losses .

[7] if our underlying assumptions and judgments prove to be inaccurate , the allowance for loan losses could be insufficient to cover actual losses .

[8] we may be required under such circumstances to further increase the provision for loan losses , which could have an adverse effect on the regulatory capital position and results of operations in future periods .

[9] during the normal course of conducting examinations , our banking regulators , the occ and federal reserve , continue to review our business and practices .

[10] this process is dynamic and ongoing and we cannot be certain that additional changes or actions will not result from their continuing review .

[11] valuation of goodwill and other intangible assets description goodwill and other intangible assets are evaluated for impairment on an annual basis as of november 30 and in interim periods when events or changes indicate the carrying value may not be recoverable , such as a significant deterioration in the operating environment or a decision to sell or dispose of a reporting unit .

[12] goodwill and other intangible assets net of amortization were $ 1.8 billion and $ 0.2 billion , respectively , at december 31 , 2013 .

[13] judgments goodwill is allocated to reporting units , which are components of the business that are one level below operating segments .

[14] reporting units are evaluated for impairment individually during the annual assessment .

[15] estimating the fair value of reporting units and the assets , liabilities and intangible assets of a reporting unit is a subjective process that involves the use of estimates and judgments , particularly related to cash flows , the appropriate discount rates and an applicable control premium .

[16] management judgment is required to assess whether the carrying value of the reporting unit can be supported by the fair value of the individual reporting unit .

[17] there are various valuation methodologies , such as the market approach or discounted cash flow methods , that may be used to estimate the fair value of reporting units .

[18] in applying these methodologies , we utilize a number of factors , including actual operating results , future business plans , economic projections , and market data .

[19] the following table shows the comparative data for the amount of goodwill allocated to our reporting units ( dollars in millions ) : .

### Source table (indices preserved)

```json
[
  [
    "reporting unit",
    "december 31 , 2013",
    "december 31 , 2012"
  ],
  [
    "retail brokerage",
    "$ 1791.8",
    "$ 1791.8"
  ],
  [
    "market making",
    "2014",
    "142.4"
  ],
  [
    "total goodwill",
    "$ 1791.8",
    "$ 1934.2"
  ]
]
```

### Source post-text

[0] .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1791.8",
        "source_pointer": "/table/1/2",
        "quote": "$ 1791.8"
      },
      {
        "value": "142.4",
        "source_pointer": "/table/2/2",
        "quote": "142.4"
      }
    ]
  },
  "executed_release_value": "12.6",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 1791.8",
      "table_header": [
        "reporting unit",
        "december 31 , 2013",
        "december 31 , 2012"
      ],
      "table_row": [
        "retail brokerage",
        "$ 1791.8",
        "$ 1791.8"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "142.4",
      "table_header": [
        "reporting unit",
        "december 31 , 2013",
        "december 31 , 2012"
      ],
      "table_row": [
        "market making",
        "2014",
        "142.4"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1791.8",
        "source_pointer": "/table/1/1",
        "quote": "$ 1791.8"
      },
      {
        "value": "142.4",
        "source_pointer": "/table/2/2",
        "quote": "142.4"
      }
    ]
  },
  "executed_release_value": "12.6",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 1791.8",
      "table_header": [
        "reporting unit",
        "december 31 , 2013",
        "december 31 , 2012"
      ],
      "table_row": [
        "retail brokerage",
        "$ 1791.8",
        "$ 1791.8"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "142.4",
      "table_header": [
        "reporting unit",
        "december 31 , 2013",
        "december 31 , 2012"
      ],
      "table_row": [
        "market making",
        "2014",
        "142.4"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.26 | 0.3 | 0.28 | [state](model-inputs/finqa-train-3544-swap-original-A.json) |
| original | B | 0.25 | 0.24 | 0.245 | [state](model-inputs/finqa-train-3544-swap-original-B.json) |
| explicit_column | A | 0.08 | 0.07 | 0.075 | [state](model-inputs/finqa-train-3544-swap-explicit_column-A.json) |
| explicit_column | B | 0.07 | 0.09 | 0.08 | [state](model-inputs/finqa-train-3544-swap-explicit_column-B.json) |

## case-15 / finqa-train:4105

what is the net change in reserve for future policy benefits during 2011?

Requested unit: thousands of USD. Source page: `RE/2012/page_123.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=A, Y=B.

Returned rationale: The 2011 reserve change is 67187 versus 63002. Y uses 2011 ending and beginning; X uses 2012 beginning balance, which equals the 2011 ending stock.

### Source pre-text

[0] at december 31 , 2012 , the gross reserves for a&e losses were comprised of $ 138449 thousand representing case reserves reported by ceding companies , $ 90637 thousand representing additional case reserves established by the company on assumed reinsurance claims , $ 36667 thousand representing case reserves established by the company on direct excess insurance claims , including mt .

[1] mckinley , and $ 177068 thousand representing ibnr reserves .

[2] with respect to asbestos only , at december 31 , 2012 , the company had gross asbestos loss reserves of $ 422849 thousand , or 95.5% ( 95.5 % ) , of total a&e reserves , of which $ 339654 thousand was for assumed business and $ 83195 thousand was for direct business .

[3] future policy benefit reserve .

[4] activity in the reserve for future policy benefits is summarized for the periods indicated: .

### Source table (indices preserved)

```json
[
  [
    "( dollars in thousands )",
    "at december 31 , 2012",
    "at december 31 , 2011",
    "at december 31 , 2010"
  ],
  [
    "balance at beginning of year",
    "$ 67187",
    "$ 63002",
    "$ 64536"
  ],
  [
    "liabilities assumed",
    "126",
    "176",
    "172"
  ],
  [
    "adjustments to reserves",
    "2365",
    "8449",
    "2944"
  ],
  [
    "benefits paid in the current year",
    "-3571 ( 3571 )",
    "-4440 ( 4440 )",
    "-4650 ( 4650 )"
  ],
  [
    "balance at end of year",
    "$ 66107",
    "$ 67187",
    "$ 63002"
  ]
]
```

### Source post-text

[0] 4 .

[1] fair value the company 2019s fixed maturity and equity securities are primarily managed by third party investment asset managers .

[2] the investment asset managers obtain prices from nationally recognized pricing services .

[3] these services seek to utilize market data and observations in their evaluation process .

[4] they use pricing applications that vary by asset class and incorporate available market information and when fixed maturity securities do not trade on a daily basis the services will apply available information through processes such as benchmark curves , benchmarking of like securities , sector groupings and matrix pricing .

[5] in addition , they use model processes , such as the option adjusted spread model to develop prepayment and interest rate scenarios for securities that have prepayment features .

[6] in limited instances where prices are not provided by pricing services or in rare instances when a manager may not agree with the pricing service , price quotes on a non-binding basis are obtained from investment brokers .

[7] the investment asset managers do not make any changes to prices received from either the pricing services or the investment brokers .

[8] in addition , the investment asset managers have procedures in place to review the reasonableness of the prices from the service providers and may request verification of the prices .

[9] in addition , the company continually performs analytical reviews of price changes and tests the prices on a random basis to an independent pricing source .

[10] no material variances were noted during these price validation procedures .

[11] in limited situations , where financial markets are inactive or illiquid , the company may use its own assumptions about future cash flows and risk-adjusted discount rates to determine fair value .

[12] the company made no such adjustments at december 31 , 2012 and 2011 .

[13] the company internally manages a small public equity portfolio which had a fair value at december 31 , 2012 of $ 117602 thousand and all prices were obtained from publically published sources .

[14] equity securities in u.s .

[15] denominated currency are categorized as level 1 , quoted prices in active markets for identical assets , since the securities are actively traded on an exchange and prices are based on quoted prices from the exchange .

[16] equity securities traded on foreign exchanges are categorized as level 2 due to potential foreign exchange adjustments to fair or market value .

[17] fixed maturity securities are generally categorized as level 2 , significant other observable inputs , since a particular security may not have traded but the pricing services are able to use valuation models with observable market inputs such as interest rate yield curves and prices for similar fixed maturity securities in terms of issuer , maturity and seniority .

[18] valuations that are derived from techniques in which one or more of the significant inputs are unobservable ( including assumptions about risk ) are categorized as level 3 .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "thousands of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "67187",
        "source_pointer": "/table/1/1",
        "quote": "$ 67187"
      },
      {
        "value": "63002",
        "source_pointer": "/table/1/2",
        "quote": "$ 63002"
      }
    ]
  },
  "executed_release_value": "4185",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 67187",
      "table_header": [
        "( dollars in thousands )",
        "at december 31 , 2012",
        "at december 31 , 2011",
        "at december 31 , 2010"
      ],
      "table_row": [
        "balance at beginning of year",
        "$ 67187",
        "$ 63002",
        "$ 64536"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 63002",
      "table_header": [
        "( dollars in thousands )",
        "at december 31 , 2012",
        "at december 31 , 2011",
        "at december 31 , 2010"
      ],
      "table_row": [
        "balance at beginning of year",
        "$ 67187",
        "$ 63002",
        "$ 64536"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "thousands of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "67187",
        "source_pointer": "/table/5/2",
        "quote": "$ 67187"
      },
      {
        "value": "63002",
        "source_pointer": "/table/1/2",
        "quote": "$ 63002"
      }
    ]
  },
  "executed_release_value": "4185",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/5/2",
      "referenced_text": "$ 67187",
      "table_header": [
        "( dollars in thousands )",
        "at december 31 , 2012",
        "at december 31 , 2011",
        "at december 31 , 2010"
      ],
      "table_row": [
        "balance at end of year",
        "$ 66107",
        "$ 67187",
        "$ 63002"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 63002",
      "table_header": [
        "( dollars in thousands )",
        "at december 31 , 2012",
        "at december 31 , 2011",
        "at december 31 , 2010"
      ],
      "table_row": [
        "balance at beginning of year",
        "$ 67187",
        "$ 63002",
        "$ 64536"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.3 | 0.36 | 0.33 | [state](model-inputs/finqa-train-4105-swap-original-A.json) |
| original | B | 0.79 | 0.82 | 0.805 | [state](model-inputs/finqa-train-4105-swap-original-B.json) |
| explicit_column | A | 0.37 | 0.38 | 0.375 | [state](model-inputs/finqa-train-4105-swap-explicit_column-A.json) |
| explicit_column | B | 0.88 | 0.88 | 0.88 | [state](model-inputs/finqa-train-4105-swap-explicit_column-B.json) |

## case-16 / finqa-train:528

what was the net increase in aro during the period , in millions?

Requested unit: millions of USD. Source page: `HII/2011/page_86.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=A, Y=B.

Returned rationale: X measures the full disclosed ARO window from January 1, 2009 ($3) to December 31, 2011 ($25). Y starts from December 31, 2009, a later balance that equals $3 only because 2009 net activity was zero.

### Source pre-text

[0] except for long-term debt , the carrying amounts of the company 2019s other financial instruments are measured at fair value or approximate fair value due to the short-term nature of these instruments .

[1] asset retirement obligations 2014the company records all known asset retirement obligations within other current liabilities for which the liability 2019s fair value can be reasonably estimated , including certain asbestos removal , asset decommissioning and contractual lease restoration obligations .

[2] the changes in the asset retirement obligation carrying amounts during 2011 , 2010 and 2009 were as follows : ( $ in millions ) retirement obligations .

### Source table (indices preserved)

```json
[
  [
    "( $ in millions )",
    "asset retirement obligations"
  ],
  [
    "balance at january 1 2009",
    "$ 3"
  ],
  [
    "accretion expense",
    "0"
  ],
  [
    "payment of asset retirement obligation",
    "0"
  ],
  [
    "balance at december 31 2009",
    "3"
  ],
  [
    "obligation relating to the future retirement of a facility",
    "17"
  ],
  [
    "accretion expense",
    "0"
  ],
  [
    "payment of asset retirement obligation",
    "0"
  ],
  [
    "balance at december 31 2010",
    "20"
  ],
  [
    "obligation relating to the future retirement of a facility",
    "5"
  ],
  [
    "accretion expense",
    "0"
  ],
  [
    "payment of asset retirement obligation",
    "0"
  ],
  [
    "balance at december 31 2011",
    "$ 25"
  ]
]
```

### Source post-text

[0] the company also has known conditional asset retirement obligations related to assets currently in use , such as certain asbestos remediation and asset decommissioning activities to be performed in the future , that were not reasonably estimable as of december 31 , 2011 and 2010 , due to insufficient information about the timing and method of settlement of the obligation .

[1] accordingly , the fair value of these obligations has not been recorded in the consolidated financial statements .

[2] environmental remediation and/or asset decommissioning of the relevant facilities may be required when the company ceases to utilize these facilities .

[3] in addition , there may be conditional environmental asset retirement obligations that the company has not yet discovered .

[4] income taxes 2014income tax expense and other income tax related information contained in the financial statements for periods before the spin-off are presented as if the company filed its own tax returns on a stand-alone basis , while similar information for periods after the spin-off reflect the company 2019s positions to be filed in its own tax returns in the future .

[5] income tax expense and other related information are based on the prevailing statutory rates for u.s .

[6] federal income taxes and the composite state income tax rate for the company for each period presented .

[7] state and local income and franchise tax provisions are allocable to contracts in process and , accordingly , are included in general and administrative expenses .

[8] deferred income taxes are recorded when revenues and expenses are recognized in different periods for financial statement purposes than for tax return purposes .

[9] deferred tax asset or liability account balances are calculated at the balance sheet date using current tax laws and rates in effect .

[10] determinations of the expected realizability of deferred tax assets and the need for any valuation allowances against these deferred tax assets were evaluated based upon the stand-alone tax attributes of the company , and an $ 18 million valuation allowance was deemed necessary as of december 31 , 2011 .

[11] no valuation allowance was deemed necessary as of december 31 , 2010 .

[12] uncertain tax positions meeting the more-likely-than-not recognition threshold , based on the merits of the position , are recognized in the financial statements .

[13] we recognize the amount of tax benefit that is greater than 50% ( 50 % ) likely to be realized upon ultimate settlement with the related tax authority .

[14] if a tax position does not meet the minimum statutory threshold to avoid payment of penalties , we recognize an expense for the amount of the penalty in the period the tax position is claimed or expected to be claimed in our tax return .

[15] penalties , if probable and reasonably estimable , are recognized as a component of income tax expense .

[16] we also recognize accrued interest related to uncertain tax positions in income tax expense .

[17] the timing and amount of accrued interest is determined by the applicable tax law associated with an underpayment of income taxes .

[18] see note 12 : income taxes .

[19] under existing gaap , changes in accruals associated with uncertainties are recorded in earnings in the period they are determined. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "25",
        "source_pointer": "/table/12/1",
        "quote": "$ 25"
      },
      {
        "value": "3",
        "source_pointer": "/table/1/1",
        "quote": "$ 3"
      }
    ]
  },
  "executed_release_value": "22",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/12/1",
      "referenced_text": "$ 25",
      "table_header": [
        "( $ in millions )",
        "asset retirement obligations"
      ],
      "table_row": [
        "balance at december 31 2011",
        "$ 25"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 3",
      "table_header": [
        "( $ in millions )",
        "asset retirement obligations"
      ],
      "table_row": [
        "balance at january 1 2009",
        "$ 3"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "25",
        "source_pointer": "/table/12/1",
        "quote": "$ 25"
      },
      {
        "value": "3",
        "source_pointer": "/table/4/1",
        "quote": "3"
      }
    ]
  },
  "executed_release_value": "22",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/12/1",
      "referenced_text": "$ 25",
      "table_header": [
        "( $ in millions )",
        "asset retirement obligations"
      ],
      "table_row": [
        "balance at december 31 2011",
        "$ 25"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/4/1",
      "referenced_text": "3",
      "table_header": [
        "( $ in millions )",
        "asset retirement obligations"
      ],
      "table_row": [
        "balance at december 31 2009",
        "3"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.74 | 0.73 | 0.735 | [state](model-inputs/finqa-train-528-swap-original-A.json) |
| original | B | 0.75 | 0.74 | 0.745 | [state](model-inputs/finqa-train-528-swap-original-B.json) |
| explicit_column | A | 0.82 | 0.82 | 0.82 | [state](model-inputs/finqa-train-528-swap-explicit_column-A.json) |
| explicit_column | B | 0.73 | 0.71 | 0.72 | [state](model-inputs/finqa-train-528-swap-explicit_column-B.json) |

## case-17 / finqa-train:4296

what percentage of the 2016 ratings profile of derivative receivables had a rating equivalent for junk ratings?

Requested unit: percent. Source page: `JPM/2016/page_141.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Junk share is 2016 BB-to-B 18% plus 2016 CCC-and-below 2%. Y takes both 2016 percentages. X takes the CCC 2% from the 2015 percentage column, a different year with the same printed rate.

### Source pre-text

[0] jpmorgan chase & co./2016 annual report 103 risk in the derivatives portfolio .

[1] in addition , the firm 2019s risk management process takes into consideration the potential impact of wrong-way risk , which is broadly defined as the potential for increased correlation between the firm 2019s exposure to a counterparty ( avg ) and the counterparty 2019s credit quality .

[2] many factors may influence the nature and magnitude of these correlations over time .

[3] to the extent that these correlations are identified , the firm may adjust the cva associated with that counterparty 2019s avg .

[4] the firm risk manages exposure to changes in cva by entering into credit derivative transactions , as well as interest rate , foreign exchange , equity and commodity derivative transactions .

[5] the accompanying graph shows exposure profiles to the firm 2019s current derivatives portfolio over the next 10 years as calculated by the peak , dre and avg metrics .

[6] the three measures generally show that exposure will decline after the first year , if no new trades are added to the portfolio .

[7] exposure profile of derivatives measures december 31 , 2016 ( in billions ) the following table summarizes the ratings profile by derivative counterparty of the firm 2019s derivative receivables , including credit derivatives , net of all collateral , at the dates indicated .

[8] the ratings scale is based on the firm 2019s internal ratings , which generally correspond to the ratings as defined by s&p and moody 2019s .

[9] ratings profile of derivative receivables rating equivalent 2016 2015 ( a ) december 31 , ( in millions , except ratios ) exposure net of all collateral % (  % ) of exposure net of all collateral exposure net of all collateral % (  % ) of exposure net of all collateral .

### Source table (indices preserved)

```json
[
  [
    "rating equivalent december 31 ( in millions except ratios )",
    "rating equivalent exposure net of all collateral",
    "rating equivalent % (  % ) of exposure netof all collateral",
    "exposure net of all collateral",
    "% (  % ) of exposure netof all collateral"
  ],
  [
    "aaa/aaa to aa-/aa3",
    "$ 11449",
    "28% ( 28 % )",
    "$ 10371",
    "24% ( 24 % )"
  ],
  [
    "a+/a1 to a-/a3",
    "8505",
    "20",
    "10595",
    "25"
  ],
  [
    "bbb+/baa1 to bbb-/baa3",
    "13127",
    "32",
    "13807",
    "32"
  ],
  [
    "bb+/ba1 to b-/b3",
    "7308",
    "18",
    "7500",
    "17"
  ],
  [
    "ccc+/caa1 and below",
    "984",
    "2",
    "824",
    "2"
  ],
  [
    "total",
    "$ 41373",
    "100% ( 100 % )",
    "$ 43097",
    "100% ( 100 % )"
  ]
]
```

### Source post-text

[0] ( a ) prior period amounts have been revised to conform with the current period presentation .

[1] as previously noted , the firm uses collateral agreements to mitigate counterparty credit risk .

[2] the percentage of the firm 2019s derivatives transactions subject to collateral agreements 2014 excluding foreign exchange spot trades , which are not typically covered by collateral agreements due to their short maturity 2014 was 90% ( 90 % ) as of december 31 , 2016 , largely unchanged compared with 87% ( 87 % ) as of december 31 , 2015 .

[3] credit derivatives the firm uses credit derivatives for two primary purposes : first , in its capacity as a market-maker , and second , as an end-user to manage the firm 2019s own credit risk associated with various exposures .

[4] for a detailed description of credit derivatives , see credit derivatives in note 6 .

[5] credit portfolio management activities included in the firm 2019s end-user activities are credit derivatives used to mitigate the credit risk associated with traditional lending activities ( loans and unfunded commitments ) and derivatives counterparty exposure in the firm 2019s wholesale businesses ( collectively , 201ccredit portfolio management 201d activities ) .

[6] information on credit portfolio management activities is provided in the table below .

[7] for further information on derivatives used in credit portfolio management activities , see credit derivatives in note 6 .

[8] the firm also uses credit derivatives as an end-user to manage other exposures , including credit risk arising from certain securities held in the firm 2019s market-making businesses .

[9] these credit derivatives are not included in credit portfolio management activities ; for further information on these credit derivatives as well as credit derivatives used in the firm 2019s capacity as a market-maker in credit derivatives , see credit derivatives in note 6. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "percent",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "18",
        "source_pointer": "/table/4/2",
        "quote": "18"
      },
      {
        "value": "2",
        "source_pointer": "/table/5/2",
        "quote": "2"
      }
    ]
  },
  "executed_release_value": "20",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/2",
      "referenced_text": "18",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "bb+/ba1 to b-/b3",
        "7308",
        "18",
        "7500",
        "17"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/5/2",
      "referenced_text": "2",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "ccc+/caa1 and below",
        "984",
        "2",
        "824",
        "2"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "percent",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "18",
        "source_pointer": "/table/4/2",
        "quote": "18"
      },
      {
        "value": "2",
        "source_pointer": "/table/5/4",
        "quote": "2"
      }
    ]
  },
  "executed_release_value": "20",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/2",
      "referenced_text": "18",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "bb+/ba1 to b-/b3",
        "7308",
        "18",
        "7500",
        "17"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/5/4",
      "referenced_text": "2",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "ccc+/caa1 and below",
        "984",
        "2",
        "824",
        "2"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.89 | 0.9 | 0.895 | [state](model-inputs/finqa-train-4296-swap-original-A.json) |
| original | B | 0.9 | 0.89 | 0.895 | [state](model-inputs/finqa-train-4296-swap-original-B.json) |
| explicit_column | A | 0.91 | 0.9 | 0.905 | [state](model-inputs/finqa-train-4296-swap-explicit_column-A.json) |
| explicit_column | B | 0.75 | 0.77 | 0.76 | [state](model-inputs/finqa-train-4296-swap-explicit_column-B.json) |

## case-18 / finqa-train:2829

what is the current tax examination period in california , in years?

Requested unit: years. Source page: `HII/2015/page_101.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Y uses California's open years 2010 and 2014. X takes the 2014 end year from the Louisiana row, a different jurisdiction that shares the same end year.

### Source pre-text

[0] interest and penalties with respect to unrecognized tax benefits were $ 3 million as of each of december 31 , 2015 and 2014 .

[1] during 2013 , the company recorded a reduction of $ 14 million to its liability for uncertain tax positions related to a change approved by the irs for the allocation of interest costs to long term construction contracts at ingalls .

[2] this change was made on a prospective basis only and did not impact the tax returns filed for years prior to 2013 .

[3] the following table summarizes the tax years that are either currently under examination or remain open under the applicable statute of limitations and subject to examination by the major tax jurisdictions in which the company operates: .

### Source table (indices preserved)

```json
[
  [
    "jurisdiction united states",
    "jurisdiction 2007",
    "jurisdiction -",
    "2014"
  ],
  [
    "california",
    "2010",
    "-",
    "2014"
  ],
  [
    "louisiana",
    "2012",
    "-",
    "2014"
  ],
  [
    "mississippi",
    "2012",
    "-",
    "2014"
  ],
  [
    "virginia",
    "2012",
    "-",
    "2014"
  ]
]
```

### Source post-text

[0] although the company believes it has adequately provided for all uncertain tax positions , amounts asserted by taxing authorities could be greater than the company's accrued position .

[1] accordingly , additional provisions for federal and state income tax related matters could be recorded in the future as revised estimates are made or the underlying matters are effectively settled or otherwise resolved .

[2] conversely , the company could settle positions with the tax authorities for amounts lower than have been accrued .

[3] the company believes that it is reasonably possible that during the next 12 months the company's liability for uncertain tax positions may decrease by approximately $ 2 million due to statute of limitation expirations .

[4] the company recognizes accrued interest and penalties related to uncertain tax positions in income tax expense .

[5] the irs is currently conducting an examination of northrop grumman's consolidated tax returns , of which hii was part , for the years 2007 through the spin-off .

[6] during 2013 the company entered into the pre-compliance assurance process with the irs for years 2011 and 2012 .

[7] the company is part of the irs compliance assurance process program for the 2014 , 2015 , and 2016 tax years .

[8] open tax years related to state jurisdictions remain subject to examination .

[9] as of march 31 , 2011 , the date of the spin-off , the company's liability for uncertain tax positions was approximately $ 4 million , net of federal benefit , which related solely to state income tax positions .

[10] under the terms of the separation agreement , northrop grumman is obligated to reimburse hii for any settlement liabilities paid by hii to any government authority for tax periods prior to the spin-off , which include state income taxes .

[11] as a result , the company recorded in other assets a reimbursement receivable of approximately $ 4 million , net of federal benefit , related to uncertain tax positions for state income taxes as of the date of the spin-off .

[12] in 2014 , the statute of limitations expired for the $ 4 million liability related to state uncertain tax positions as of the spin-off date .

[13] accordingly , the $ 4 million liability and the associated reimbursement receivable were written off .

[14] on september 13 , 2013 , the treasury department and the internal revenue service issued final regulations regarding the deduction and capitalization of amounts paid to acquire , produce , improve , or dispose of tangible personal property .

[15] these regulations are generally effective for tax years beginning on or after january 1 , 2014 .

[16] the application of these regulations did not have a material impact on the company's consolidated financial statements .

[17] deferred income taxes - deferred income taxes reflect the net tax effects of temporary differences between the carrying amounts of assets and liabilities for financial reporting purposes and for income tax purposes .

[18] such amounts are classified in the consolidated statements of financial position as current or non-current assets or liabilities based upon the classification of the related assets and liabilities. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2014",
        "source_pointer": "/table/1/3",
        "quote": "2014"
      },
      {
        "value": "2010",
        "source_pointer": "/table/1/1",
        "quote": "2010"
      }
    ]
  },
  "executed_release_value": "4",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/3",
      "referenced_text": "2014",
      "table_header": [
        "jurisdiction united states",
        "jurisdiction 2007",
        "jurisdiction -",
        "2014"
      ],
      "table_row": [
        "california",
        "2010",
        "-",
        "2014"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "2010",
      "table_header": [
        "jurisdiction united states",
        "jurisdiction 2007",
        "jurisdiction -",
        "2014"
      ],
      "table_row": [
        "california",
        "2010",
        "-",
        "2014"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2014",
        "source_pointer": "/table/2/3",
        "quote": "2014"
      },
      {
        "value": "2010",
        "source_pointer": "/table/1/1",
        "quote": "2010"
      }
    ]
  },
  "executed_release_value": "4",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/3",
      "referenced_text": "2014",
      "table_header": [
        "jurisdiction united states",
        "jurisdiction 2007",
        "jurisdiction -",
        "2014"
      ],
      "table_row": [
        "louisiana",
        "2012",
        "-",
        "2014"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "2010",
      "table_header": [
        "jurisdiction united states",
        "jurisdiction 2007",
        "jurisdiction -",
        "2014"
      ],
      "table_row": [
        "california",
        "2010",
        "-",
        "2014"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.87 | 0.86 | 0.865 | [state](model-inputs/finqa-train-2829-swap-original-A.json) |
| original | B | 0.59 | 0.62 | 0.605 | [state](model-inputs/finqa-train-2829-swap-original-B.json) |
| explicit_column | A | 0.78 | 0.81 | 0.795 | [state](model-inputs/finqa-train-2829-swap-explicit_column-A.json) |
| explicit_column | B | 0.68 | 0.67 | 0.675 | [state](model-inputs/finqa-train-2829-swap-explicit_column-B.json) |

## case-19 / finqa-train:3090

in the fourth quarter of 2018 vs . 2017 , what was the increase in the cash dividend per share?

Requested unit: USD per share. Source page: `AWK/2018/page_148.pdf`.

Returned labels: A **unsupported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Q4 2018 vs Q4 2017 should be December 2018 $0.455 versus December 2017 $0.415. Both sets instead subtract March 2018 $0.415; X uses December 2018 and Y uses June 2018, a different quarter at the same post-increase rate.

### Source pre-text

[0] flows of the company 2019s subsidiaries , the receipt of dividends and repayments of indebtedness from the company 2019s subsidiaries , compliance with delaware corporate and other laws , compliance with the contractual provisions of debt and other agreements , and other factors .

[1] the company 2019s dividend rate on its common stock is determined by the board of directors on a quarterly basis and takes into consideration , among other factors , current and possible future developments that may affect the company 2019s income and cash flows .

[2] when dividends on common stock are declared , they are typically paid in march , june , september and december .

[3] historically , dividends have been paid quarterly to holders of record less than 30 days prior to the distribution date .

[4] since the dividends on the company 2019s common stock are not cumulative , only declared dividends are paid .

[5] during 2018 , 2017 and 2016 , the company paid $ 319 million , $ 289 million and $ 261 million in cash dividends , respectively .

[6] the following table provides the per share cash dividends paid for the years ended december 31: .

### Source table (indices preserved)

```json
[
  [
    "",
    "2018",
    "2017",
    "2016"
  ],
  [
    "december",
    "$ 0.455",
    "$ 0.415",
    "$ 0.375"
  ],
  [
    "september",
    "$ 0.455",
    "$ 0.415",
    "$ 0.375"
  ],
  [
    "june",
    "$ 0.455",
    "$ 0.415",
    "$ 0.375"
  ],
  [
    "march",
    "$ 0.415",
    "$ 0.375",
    "$ 0.34"
  ]
]
```

### Source post-text

[0] on december 7 , 2018 , the company 2019s board of directors declared a quarterly cash dividend payment of $ 0.455 per share payable on march 1 , 2019 , to shareholders of record as of february 7 , 2019 .

[1] equity forward transaction see note 4 2014acquisitions and divestitures for information regarding the forward sale agreements entered into by the company on april 11 , 2018 , and the subsequent settlement of these agreements on june 7 , 2018 .

[2] regulatory restrictions the issuance of long-term debt or equity securities by the company or american water capital corp .

[3] ( 201cawcc 201d ) , the company 2019s wholly owned financing subsidiary , does not require authorization of any state puc if no guarantee or pledge of the regulated subsidiaries is utilized .

[4] however , state puc authorization is required to issue long-term debt at most of the company 2019s regulated subsidiaries .

[5] the company 2019s regulated subsidiaries normally obtain the required approvals on a periodic basis to cover their anticipated financing needs for a period of time or in connection with a specific financing .

[6] under applicable law , the company 2019s subsidiaries can pay dividends only from retained , undistributed or current earnings .

[7] a significant loss recorded at a subsidiary may limit the dividends that the subsidiary can distribute to american water .

[8] furthermore , the ability of the company 2019s subsidiaries to pay upstream dividends or repay indebtedness to american water is subject to compliance with applicable regulatory restrictions and financial obligations , including , for example , debt service and preferred and preference stock dividends , as well as applicable corporate , tax and other laws and regulations , and other agreements or covenants made or entered into by the company and its subsidiaries .

[9] note 10 : stock based compensation the company has granted stock options , stock units and dividend equivalents to non-employee directors , officers and other key employees of the company pursuant to the terms of its 2007 omnibus equity compensation plan ( the 201c2007 plan 201d ) .

[10] stock units under the 2007 plan generally vest based on ( i ) continued employment with the company ( 201crsus 201d ) , or ( ii ) continued employment with the company where distribution of the shares is subject to the satisfaction in whole or in part of stated performance-based goals ( 201cpsus 201d ) .

[11] the total aggregate number of shares of common stock that may be issued under the 2007 plan is 15.5 million .

[12] as of .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per share",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "0.455",
        "source_pointer": "/table/3/1",
        "quote": "$ 0.455"
      },
      {
        "value": "0.415",
        "source_pointer": "/table/4/1",
        "quote": "$ 0.415"
      }
    ]
  },
  "executed_release_value": "0.04",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/1",
      "referenced_text": "$ 0.455",
      "table_header": [
        "",
        "2018",
        "2017",
        "2016"
      ],
      "table_row": [
        "june",
        "$ 0.455",
        "$ 0.415",
        "$ 0.375"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/4/1",
      "referenced_text": "$ 0.415",
      "table_header": [
        "",
        "2018",
        "2017",
        "2016"
      ],
      "table_row": [
        "march",
        "$ 0.415",
        "$ 0.375",
        "$ 0.34"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per share",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "0.455",
        "source_pointer": "/table/1/1",
        "quote": "$ 0.455"
      },
      {
        "value": "0.415",
        "source_pointer": "/table/4/1",
        "quote": "$ 0.415"
      }
    ]
  },
  "executed_release_value": "0.04",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 0.455",
      "table_header": [
        "",
        "2018",
        "2017",
        "2016"
      ],
      "table_row": [
        "december",
        "$ 0.455",
        "$ 0.415",
        "$ 0.375"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/4/1",
      "referenced_text": "$ 0.415",
      "table_header": [
        "",
        "2018",
        "2017",
        "2016"
      ],
      "table_row": [
        "march",
        "$ 0.415",
        "$ 0.375",
        "$ 0.34"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.22 | 0.24 | 0.23 | [state](model-inputs/finqa-train-3090-swap-original-A.json) |
| original | B | 0.39 | 0.48 | 0.435 | [state](model-inputs/finqa-train-3090-swap-original-B.json) |
| explicit_column | A | 0.16 | 0.19 | 0.175 | [state](model-inputs/finqa-train-3090-swap-explicit_column-A.json) |
| explicit_column | B | 0.32 | 0.32 | 0.32 | [state](model-inputs/finqa-train-3090-swap-explicit_column-B.json) |

## case-20 / finqa-train:1431

what is the average capacity per liquids terminal in mmbbl?

Requested unit: million barrels. Source page: `KMI/2014/page_18.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Y divides liquids-terminal capacity 78.0 by liquids-terminal count 39. X uses the bulk-terminal count of 78, a different line item that happens to match the capacity figure.

### Source pre-text

[0] in direct competition with other co2 pipelines .

[1] we also compete with other interest owners in the mcelmo dome unit and the bravo dome unit for transportation of co2 to the denver city , texas market area .

[2] terminals our terminals segment includes the operations of our petroleum , chemical , ethanol and other liquids terminal facilities ( other than those included in the products pipelines segment ) and all of our coal , petroleum coke , fertilizer , steel , ores and other dry-bulk material services facilities , including all transload , engineering , conveying and other in-plant services .

[3] our terminals are located throughout the u.s .

[4] and in portions of canada .

[5] we believe the location of our facilities and our ability to provide flexibility to customers help attract new and retain existing customers at our terminals and provide us opportunities for expansion .

[6] we often classify our terminal operations based on the handling of either liquids or dry-bulk material products .

[7] in addition , we have jones act qualified product tankers that provide marine transportation of crude oil , condensate and refined products in the u.s .

[8] the following summarizes our terminals segment assets , as of december 31 , 2014 : number capacity ( mmbbl ) .

### Source table (indices preserved)

```json
[
  [
    "",
    "number",
    "capacity ( mmbbl )"
  ],
  [
    "liquids terminals",
    "39",
    "78.0"
  ],
  [
    "bulk terminals",
    "78",
    "n/a"
  ],
  [
    "materials services locations",
    "8",
    "n/a"
  ],
  [
    "jones act qualified tankers",
    "7",
    "2.3"
  ]
]
```

### Source post-text

[0] competition we are one of the largest independent operators of liquids terminals in the u.s , based on barrels of liquids terminaling capacity .

[1] our liquids terminals compete with other publicly or privately held independent liquids terminals , and terminals owned by oil , chemical and pipeline companies .

[2] our bulk terminals compete with numerous independent terminal operators , terminals owned by producers and distributors of bulk commodities , stevedoring companies and other industrial companies opting not to outsource terminal services .

[3] in some locations , competitors are smaller , independent operators with lower cost structures .

[4] our rail transloading ( material services ) operations compete with a variety of single- or multi-site transload , warehouse and terminal operators across the u.s .

[5] our jones act qualified product tankers compete with other jones act qualified vessel fleets .

[6] table of contents .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "million barrels",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "78.0",
        "source_pointer": "/table/1/2",
        "quote": "78.0"
      },
      {
        "value": "39",
        "source_pointer": "/table/1/1",
        "quote": "39"
      }
    ]
  },
  "executed_release_value": "2",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "78.0",
      "table_header": [
        "",
        "number",
        "capacity ( mmbbl )"
      ],
      "table_row": [
        "liquids terminals",
        "39",
        "78.0"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "39",
      "table_header": [
        "",
        "number",
        "capacity ( mmbbl )"
      ],
      "table_row": [
        "liquids terminals",
        "39",
        "78.0"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "million barrels",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "78.0",
        "source_pointer": "/table/2/1",
        "quote": "78"
      },
      {
        "value": "39",
        "source_pointer": "/table/1/1",
        "quote": "39"
      }
    ]
  },
  "executed_release_value": "2",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/1",
      "referenced_text": "78",
      "table_header": [
        "",
        "number",
        "capacity ( mmbbl )"
      ],
      "table_row": [
        "bulk terminals",
        "78",
        "n/a"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "39",
      "table_header": [
        "",
        "number",
        "capacity ( mmbbl )"
      ],
      "table_row": [
        "liquids terminals",
        "39",
        "78.0"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.96 | 0.95 | 0.955 | [state](model-inputs/finqa-train-1431-swap-original-A.json) |
| original | B | 0.26 | 0.29 | 0.275 | [state](model-inputs/finqa-train-1431-swap-original-B.json) |
| explicit_column | A | 0.96 | 0.96 | 0.96 | [state](model-inputs/finqa-train-1431-swap-explicit_column-A.json) |
| explicit_column | B | 0.15 | 0.13 | 0.14 | [state](model-inputs/finqa-train-1431-swap-explicit_column-B.json) |

## case-21 / finqa-train:2064

what is the total number of approved securities by the security holders?

Requested unit: securities. Source page: `GPN/2007/page_97.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Both add approved-plan column (a) and column (c). X takes column (a) from the total row and Y from the approved-plans row; the not-approved row is nil, so those cells are the same total.

### Source pre-text

[0] item 11 2014executive compensation we incorporate by reference in this item 11 the information relating to executive and director compensation contained under the headings 201cother information about the board and its committees , 201d 201ccompensation and other benefits 201d and 201creport of the compensation committee 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007 .

[1] item 12 2014security ownership of certain beneficial owners andmanagement and related stockholdermatters we incorporate by reference in this item 12 the information relating to ownership of our common stock by certain persons contained under the headings 201ccommon stock ownership of management 201d and 201ccommon stock ownership by certain other persons 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007 .

[2] we have four compensation plans under which our equity securities are authorized for issuance .

[3] the global payments inc .

[4] amended and restated 2000 long-term incentive plan , global payments inc .

[5] amended and restated 2005 incentive plan , the non-employee director stock option plan , and employee stock purchase plan have been approved by security holders .

[6] the information in the table below is as of may 31 , 2007 .

[7] for more information on these plans , see note 8 to notes to consolidated financial statements .

[8] plan category number of securities to be issued upon exercise of outstanding options , warrants and rights weighted- average exercise price of outstanding options , warrants and rights number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column ( a ) ) equity compensation plans approved by security holders: .

[9] .

[10] .

[11] .

[12] .

[13] .

[14] .

[15] .

[16] .

[17] .

[18] .

[19] .

[20] .

[21] .

[22] .

[23] .

[24] .

[25] .

[26] .

[27] .

[28] .

[29] 5171000 $ 25 7779000 ( 1 ) equity compensation plans not approved by security holders: .

[30] .

[31] .

[32] .

[33] .

[34] .

[35] .

[36] .

[37] .

[38] .

[39] .

[40] .

[41] .

[42] .

[43] .

[44] .

[45] .

[46] .

[47] .

[48] .

[49] .

[50] 2014 2014 2014 total .

[51] .

[52] .

[53] .

[54] .

[55] .

[56] .

[57] .

[58] .

[59] .

[60] .

[61] .

[62] .

[63] .

[64] .

[65] .

[66] .

[67] .

[68] .

[69] .

[70] .

[71] .

[72] .

[73] .

[74] .

[75] .

[76] .

[77] .

[78] .

[79] .

[80] .

[81] .

[82] 5171000 $ 25 7779000 ( 1 ) ( 1 ) also includes shares of common stock available for issuance other than upon the exercise of an option , warrant or right under the amended and restated 2000 non-employee director stock option plan , the amended and restated 2005 incentive plan and the amended and restated 2000 employee stock purchase item 13 2014certain relationships and related transactions , and director independence we incorporate by reference in this item 13 the information regarding certain relationships and related transactions between us and some of our affiliates and the independence of our board of directors contained under the headings 201ccertain relationships and related transactions 201d and 201cother information about the board and its committees 2014director independence 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007 .

[83] item 14 2014principal accounting fees and services we incorporate by reference in this item 14 the information regarding principal accounting fees and services contained under the heading 201cauditor information 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007. .

### Source table (indices preserved)

```json
[
  [
    "plan category",
    "number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
    "weighted- average exercise price of outstanding options warrants and rights ( b )",
    "number of securities remaining available for futureissuance under equity compensation plans ( excluding securities reflected in column ( a ) ) ( c )",
    ""
  ],
  [
    "equity compensation plans approved by security holders:",
    "5171000",
    "$ 25",
    "7779000",
    "-1 ( 1 )"
  ],
  [
    "equity compensation plans not approved by security holders:",
    "2014",
    "2014",
    "2014",
    ""
  ],
  [
    "total",
    "5171000",
    "$ 25",
    "7779000",
    "-1 ( 1 )"
  ]
]
```

### Source post-text

[0] item 11 2014executive compensation we incorporate by reference in this item 11 the information relating to executive and director compensation contained under the headings 201cother information about the board and its committees , 201d 201ccompensation and other benefits 201d and 201creport of the compensation committee 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007 .

[1] item 12 2014security ownership of certain beneficial owners andmanagement and related stockholdermatters we incorporate by reference in this item 12 the information relating to ownership of our common stock by certain persons contained under the headings 201ccommon stock ownership of management 201d and 201ccommon stock ownership by certain other persons 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007 .

[2] we have four compensation plans under which our equity securities are authorized for issuance .

[3] the global payments inc .

[4] amended and restated 2000 long-term incentive plan , global payments inc .

[5] amended and restated 2005 incentive plan , the non-employee director stock option plan , and employee stock purchase plan have been approved by security holders .

[6] the information in the table below is as of may 31 , 2007 .

[7] for more information on these plans , see note 8 to notes to consolidated financial statements .

[8] plan category number of securities to be issued upon exercise of outstanding options , warrants and rights weighted- average exercise price of outstanding options , warrants and rights number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column ( a ) ) equity compensation plans approved by security holders: .

[9] .

[10] .

[11] .

[12] .

[13] .

[14] .

[15] .

[16] .

[17] .

[18] .

[19] .

[20] .

[21] .

[22] .

[23] .

[24] .

[25] .

[26] .

[27] .

[28] .

[29] 5171000 $ 25 7779000 ( 1 ) equity compensation plans not approved by security holders: .

[30] .

[31] .

[32] .

[33] .

[34] .

[35] .

[36] .

[37] .

[38] .

[39] .

[40] .

[41] .

[42] .

[43] .

[44] .

[45] .

[46] .

[47] .

[48] .

[49] .

[50] 2014 2014 2014 total .

[51] .

[52] .

[53] .

[54] .

[55] .

[56] .

[57] .

[58] .

[59] .

[60] .

[61] .

[62] .

[63] .

[64] .

[65] .

[66] .

[67] .

[68] .

[69] .

[70] .

[71] .

[72] .

[73] .

[74] .

[75] .

[76] .

[77] .

[78] .

[79] .

[80] .

[81] .

[82] 5171000 $ 25 7779000 ( 1 ) ( 1 ) also includes shares of common stock available for issuance other than upon the exercise of an option , warrant or right under the amended and restated 2000 non-employee director stock option plan , the amended and restated 2005 incentive plan and the amended and restated 2000 employee stock purchase item 13 2014certain relationships and related transactions , and director independence we incorporate by reference in this item 13 the information regarding certain relationships and related transactions between us and some of our affiliates and the independence of our board of directors contained under the headings 201ccertain relationships and related transactions 201d and 201cother information about the board and its committees 2014director independence 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007 .

[83] item 14 2014principal accounting fees and services we incorporate by reference in this item 14 the information regarding principal accounting fees and services contained under the heading 201cauditor information 201d from our proxy statement to be delivered in connection with our 2007 annual meeting of shareholders to be held on september 26 , 2007. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "securities",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "5171000",
        "source_pointer": "/table/1/1",
        "quote": "5171000"
      },
      {
        "value": "7779000",
        "source_pointer": "/table/1/3",
        "quote": "7779000"
      }
    ]
  },
  "executed_release_value": "12950000",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "5171000",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "weighted- average exercise price of outstanding options warrants and rights ( b )",
        "number of securities remaining available for futureissuance under equity compensation plans ( excluding securities reflected in column ( a ) ) ( c )",
        ""
      ],
      "table_row": [
        "equity compensation plans approved by security holders:",
        "5171000",
        "$ 25",
        "7779000",
        "-1 ( 1 )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/3",
      "referenced_text": "7779000",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "weighted- average exercise price of outstanding options warrants and rights ( b )",
        "number of securities remaining available for futureissuance under equity compensation plans ( excluding securities reflected in column ( a ) ) ( c )",
        ""
      ],
      "table_row": [
        "equity compensation plans approved by security holders:",
        "5171000",
        "$ 25",
        "7779000",
        "-1 ( 1 )"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "securities",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "5171000",
        "source_pointer": "/table/3/1",
        "quote": "5171000"
      },
      {
        "value": "7779000",
        "source_pointer": "/table/1/3",
        "quote": "7779000"
      }
    ]
  },
  "executed_release_value": "12950000",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/1",
      "referenced_text": "5171000",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "weighted- average exercise price of outstanding options warrants and rights ( b )",
        "number of securities remaining available for futureissuance under equity compensation plans ( excluding securities reflected in column ( a ) ) ( c )",
        ""
      ],
      "table_row": [
        "total",
        "5171000",
        "$ 25",
        "7779000",
        "-1 ( 1 )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/3",
      "referenced_text": "7779000",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "weighted- average exercise price of outstanding options warrants and rights ( b )",
        "number of securities remaining available for futureissuance under equity compensation plans ( excluding securities reflected in column ( a ) ) ( c )",
        ""
      ],
      "table_row": [
        "equity compensation plans approved by security holders:",
        "5171000",
        "$ 25",
        "7779000",
        "-1 ( 1 )"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.72 | 0.73 | 0.725 | [state](model-inputs/finqa-train-2064-swap-original-A.json) |
| original | B | 0.6 | 0.57 | 0.585 | [state](model-inputs/finqa-train-2064-swap-original-B.json) |
| explicit_column | A | 0.71 | 0.72 | 0.715 | [state](model-inputs/finqa-train-2064-swap-explicit_column-A.json) |
| explicit_column | B | 0.66 | 0.63 | 0.645 | [state](model-inputs/finqa-train-2064-swap-explicit_column-B.json) |

## case-22 / finqa-train:486

what is the net change in the balance of allowance for doubtful accounts during 2016?

Requested unit: millions of USD. Source page: `ECL/2016/page_64.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: The 2016 allowance change is ending 68 versus 75. X uses 2015 ending; Y uses 2016 beginning, the same opening stock.

### Source pre-text

[0] cash and cash equivalents cash equivalents include highly-liquid investments with a maturity of three months or less when purchased .

[1] accounts receivable and allowance for doubtful accounts accounts receivable are carried at the invoiced amounts , less an allowance for doubtful accounts , and generally do not bear interest .

[2] the company estimates the balance of allowance for doubtful accounts by analyzing accounts receivable balances by age and applying historical write-off and collection trend rates .

[3] the company 2019s estimates include separately providing for customer receivables based on specific circumstances and credit conditions , and when it is deemed probable that the balance is uncollectible .

[4] account balances are charged off against the allowance when it is determined the receivable will not be recovered .

[5] the company 2019s allowance for doubtful accounts balance also includes an allowance for the expected return of products shipped and credits related to pricing or quantities shipped of $ 14 million , $ 15 million and $ 14 million as of december 31 , 2016 , 2015 , and 2014 , respectively .

[6] returns and credit activity is recorded directly to sales as a reduction .

[7] the following table summarizes the activity in the allowance for doubtful accounts: .

### Source table (indices preserved)

```json
[
  [
    "( millions )",
    "2016",
    "2015",
    "2014"
  ],
  [
    "beginning balance",
    "$ 75",
    "$ 77",
    "$ 81"
  ],
  [
    "bad debt expense",
    "20",
    "26",
    "23"
  ],
  [
    "write-offs",
    "-25 ( 25 )",
    "-22 ( 22 )",
    "-20 ( 20 )"
  ],
  [
    "other ( a )",
    "-2 ( 2 )",
    "-6 ( 6 )",
    "-7 ( 7 )"
  ],
  [
    "ending balance",
    "$ 68",
    "$ 75",
    "$ 77"
  ]
]
```

### Source post-text

[0] ( a ) other amounts are primarily the effects of changes in currency translations and the impact of allowance for returns and credits .

[1] inventory valuations inventories are valued at the lower of cost or market .

[2] certain u.s .

[3] inventory costs are determined on a last-in , first-out ( 201clifo 201d ) basis .

[4] lifo inventories represented 40% ( 40 % ) and 39% ( 39 % ) of consolidated inventories as of december 31 , 2016 and 2015 , respectively .

[5] lifo inventories include certain legacy nalco u.s .

[6] inventory acquired at fair value as part of the nalco merger .

[7] all other inventory costs are determined using either the average cost or first-in , first-out ( 201cfifo 201d ) methods .

[8] inventory values at fifo , as shown in note 5 , approximate replacement cost .

[9] during 2015 , the company improved and standardized estimates related to its inventory reserves and product costing , resulting in a net pre-tax charge of approximately $ 6 million .

[10] separately , the actions resulted in a charge of $ 20.6 million related to inventory reserve calculations , partially offset by a gain of $ 14.5 million related to the capitalization of certain cost components into inventory .

[11] during 2016 , the company took additional actions to improve and standardize estimates related to the capitalization of certain cost components into inventory , which resulted in a gain of $ 6.2 million .

[12] these items are reflected within special ( gains ) and charges , as discussed in note 3 .

[13] property , plant and equipment property , plant and equipment assets are stated at cost .

[14] merchandising and customer equipment consists principally of various dispensing systems for the company 2019s cleaning and sanitizing products , dishwashing machines and process control and monitoring equipment .

[15] certain dispensing systems capitalized by the company are accounted for on a mass asset basis , whereby equipment is capitalized and depreciated as a group and written off when fully depreciated .

[16] the company capitalizes both internal and external costs of development or purchase of computer software for internal use .

[17] costs incurred for data conversion , training and maintenance associated with capitalized software are expensed as incurred .

[18] expenditures for major renewals and improvements , which significantly extend the useful lives of existing plant and equipment , are capitalized and depreciated .

[19] expenditures for repairs and maintenance are charged to expense as incurred .

[20] upon retirement or disposition of plant and equipment , the cost and related accumulated depreciation are removed from the accounts and any resulting gain or loss is recognized in income .

[21] depreciation is charged to operations using the straight-line method over the assets 2019 estimated useful lives ranging from 5 to 40 years for buildings and leasehold improvements , 3 to 20 years for machinery and equipment , 3 to 15 years for merchandising and customer equipment and 3 to 7 years for capitalized software .

[22] the straight-line method of depreciation reflects an appropriate allocation of the cost of the assets to earnings in proportion to the amount of economic benefits obtained by the company in each reporting period .

[23] depreciation expense was $ 561 million , $ 560 million and $ 558 million for 2016 , 2015 and 2014 , respectively. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "68",
        "source_pointer": "/table/5/1",
        "quote": "$ 68"
      },
      {
        "value": "75",
        "source_pointer": "/table/1/1",
        "quote": "$ 75"
      }
    ]
  },
  "executed_release_value": "-7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/5/1",
      "referenced_text": "$ 68",
      "table_header": [
        "( millions )",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "ending balance",
        "$ 68",
        "$ 75",
        "$ 77"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 75",
      "table_header": [
        "( millions )",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "beginning balance",
        "$ 75",
        "$ 77",
        "$ 81"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "68",
        "source_pointer": "/table/5/1",
        "quote": "$ 68"
      },
      {
        "value": "75",
        "source_pointer": "/table/5/2",
        "quote": "$ 75"
      }
    ]
  },
  "executed_release_value": "-7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/5/1",
      "referenced_text": "$ 68",
      "table_header": [
        "( millions )",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "ending balance",
        "$ 68",
        "$ 75",
        "$ 77"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/5/2",
      "referenced_text": "$ 75",
      "table_header": [
        "( millions )",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "ending balance",
        "$ 68",
        "$ 75",
        "$ 77"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.92 | 0.92 | 0.92 | [state](model-inputs/finqa-train-486-swap-original-A.json) |
| original | B | 0.78 | 0.68 | 0.73 | [state](model-inputs/finqa-train-486-swap-original-B.json) |
| explicit_column | A | 0.92 | 0.93 | 0.925 | [state](model-inputs/finqa-train-486-swap-explicit_column-A.json) |
| explicit_column | B | 0.84 | 0.89 | 0.865 | [state](model-inputs/finqa-train-486-swap-explicit_column-B.json) |

## case-23 / finqa-train:4363

considering the years 2008 and 2009 , what is the variation observed in the foreign currency translation , in millions?

Requested unit: millions of USD. Source page: `AON/2009/page_90.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=A, Y=B.

Returned rationale: X compares the foreign-currency-translation line for 2009 (2) and 2008 (-6). Y replaces the 2009 FX amount with 2009 current-year tax-position additions, a different line that also equals 2.

### Source pre-text

[0] at december 31 , 2009 , aon had domestic federal operating loss carryforwards of $ 7 million that will expire at various dates from 2010 to 2024 , state operating loss carryforwards of $ 513 million that will expire at various dates from 2010 to 2028 , and foreign operating and capital loss carryforwards of $ 453 million and $ 252 million , respectively , nearly all of which are subject to indefinite carryforward .

[1] unrecognized tax benefits the following is a reconciliation of the company 2019s beginning and ending amount of unrecognized tax benefits ( in millions ) : .

### Source table (indices preserved)

```json
[
  [
    "",
    "2009",
    "2008"
  ],
  [
    "balance at january 1",
    "$ 86",
    "$ 70"
  ],
  [
    "additions based on tax positions related to the current year",
    "2",
    "5"
  ],
  [
    "additions for tax positions of prior years",
    "5",
    "12"
  ],
  [
    "reductions for tax positions of prior years",
    "-11 ( 11 )",
    "-11 ( 11 )"
  ],
  [
    "settlements",
    "-10 ( 10 )",
    "-4 ( 4 )"
  ],
  [
    "lapse of statute of limitations",
    "-3 ( 3 )",
    "-1 ( 1 )"
  ],
  [
    "acquisitions",
    "6",
    "21"
  ],
  [
    "foreign currency translation",
    "2",
    "-6 ( 6 )"
  ],
  [
    "balance at december 31",
    "$ 77",
    "$ 86"
  ]
]
```

### Source post-text

[0] as of december 31 , 2009 , $ 61 million of unrecognized tax benefits would impact the effective tax rate if recognized .

[1] aon does not expect the unrecognized tax positions to change significantly over the next twelve months .

[2] the company recognizes penalties and interest related to unrecognized income tax benefits in its provision for income taxes .

[3] aon accrued potential penalties of less than $ 1 million during each of 2009 , 2008 and 2007 .

[4] aon accrued interest of $ 2 million during 2009 and less than $ 1 million during both 2008 and 2007 .

[5] as of december 31 , 2009 and 2008 , aon has recorded a liability for penalties of $ 5 million and $ 4 million , respectively , and for interest of $ 18 million and $ 14 million , respectively .

[6] aon and its subsidiaries file income tax returns in the u.s .

[7] federal jurisdiction as well as various state and international jurisdictions .

[8] aon has substantially concluded all u.s .

[9] federal income tax matters for years through 2006 .

[10] material u.s .

[11] state and local income tax jurisdiction examinations have been concluded for years through 2002 .

[12] aon has concluded income tax examinations in its primary international jurisdictions through 2002. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2",
        "source_pointer": "/table/8/1",
        "quote": "2"
      },
      {
        "value": "-6",
        "source_pointer": "/table/8/2",
        "quote": "-6 ( 6 )"
      }
    ]
  },
  "executed_release_value": "8",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/8/1",
      "referenced_text": "2",
      "table_header": [
        "",
        "2009",
        "2008"
      ],
      "table_row": [
        "foreign currency translation",
        "2",
        "-6 ( 6 )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/8/2",
      "referenced_text": "-6 ( 6 )",
      "table_header": [
        "",
        "2009",
        "2008"
      ],
      "table_row": [
        "foreign currency translation",
        "2",
        "-6 ( 6 )"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2",
        "source_pointer": "/table/2/1",
        "quote": "2"
      },
      {
        "value": "-6",
        "source_pointer": "/table/8/2",
        "quote": "-6 ( 6 )"
      }
    ]
  },
  "executed_release_value": "8",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/1",
      "referenced_text": "2",
      "table_header": [
        "",
        "2009",
        "2008"
      ],
      "table_row": [
        "additions based on tax positions related to the current year",
        "2",
        "5"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/8/2",
      "referenced_text": "-6 ( 6 )",
      "table_header": [
        "",
        "2009",
        "2008"
      ],
      "table_row": [
        "foreign currency translation",
        "2",
        "-6 ( 6 )"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.92 | 0.92 | 0.92 | [state](model-inputs/finqa-train-4363-swap-original-A.json) |
| original | B | 0.07 | 0.09 | 0.08 | [state](model-inputs/finqa-train-4363-swap-original-B.json) |
| explicit_column | A | 0.93 | 0.95 | 0.94 | [state](model-inputs/finqa-train-4363-swap-explicit_column-A.json) |
| explicit_column | B | 0.14 | 0.12 | 0.13 | [state](model-inputs/finqa-train-4363-swap-explicit_column-B.json) |

## case-24 / finqa-train:5576

for how many years will entergy corporation run the indian point 2 power plant?

Requested unit: years. Source page: `ETR/2016/page_267.pdf`.

Returned labels: A **unsupported**, B **unsupported**. Original display: X=A, Y=B.

Returned rationale: The question asks how long Entergy will run Indian Point 2, but both sets use Indian Point 3's 2015 license expiration. X pairs that with IP3's November 2000 acquisition; Y pairs it with Fitzpatrick's November 2000 acquisition.

### Source pre-text

[0] part i item 1 entergy corporation , utility operating companies , and system energy including the continued effectiveness of the clean energy standards/zero emissions credit program ( ces/zec ) , the establishment of certain long-term agreements on acceptable terms with the energy research and development authority of the state of new york in connection with the ces/zec program , and nypsc approval of the transaction on acceptable terms , entergy refueled the fitzpatrick plant in january and february 2017 .

[1] in october 2015 , entergy determined that it would close the pilgrim plant .

[2] the decision came after management 2019s extensive analysis of the economics and operating life of the plant following the nrc 2019s decision in september 2015 to place the plant in its 201cmultiple/repetitive degraded cornerstone column 201d ( column 4 ) of its reactor oversight process action matrix .

[3] the pilgrim plant is expected to cease operations on may 31 , 2019 , after refueling in the spring of 2017 and operating through the end of that fuel cycle .

[4] in december 2015 , entergy wholesale commodities closed on the sale of its 583 mw rhode island state energy center ( risec ) , in johnston , rhode island .

[5] the base sales price , excluding adjustments , was approximately $ 490 million .

[6] entergy wholesale commodities purchased risec for $ 346 million in december 2011 .

[7] in december 2016 , entergy announced that it reached an agreement with consumers energy to terminate the ppa for the palisades plant on may 31 , 2018 .

[8] pursuant to the ppa termination agreement , consumers energy will pay entergy $ 172 million for the early termination of the ppa .

[9] the ppa termination agreement is subject to regulatory approvals .

[10] separately , and assuming regulatory approvals are obtained for the ppa termination agreement , entergy intends to shut down the palisades nuclear power plant permanently on october 1 , 2018 , after refueling in the spring of 2017 and operating through the end of that fuel cycle .

[11] entergy expects to enter into a new ppa with consumers energy under which the plant would continue to operate through october 1 , 2018 .

[12] in january 2017 , entergy announced that it reached a settlement with new york state to shut down indian point 2 by april 30 , 2020 and indian point 3 by april 30 , 2021 , and resolve all new york state-initiated legal challenges to indian point 2019s operating license renewal .

[13] as part of the settlement , new york state has agreed to issue indian point 2019s water quality certification and coastal zone management act consistency certification and to withdraw its objection to license renewal before the nrc .

[14] new york state also has agreed to issue a water discharge permit , which is required regardless of whether the plant is seeking a renewed nrc license .

[15] the shutdowns are conditioned , among other things , upon such actions being taken by new york state .

[16] even without opposition , the nrc license renewal process is expected to continue at least into 2018 .

[17] with the settlement concerning indian point , entergy now has announced plans for the disposition of all of the entergy wholesale commodities nuclear power plants , including the sales of vermont yankee and fitzpatrick , and the earlier than previously expected shutdowns of pilgrim , palisades , indian point 2 , and indian point 3 .

[18] see 201centergy wholesale commodities exit from the merchant power business 201d for further discussion .

[19] property nuclear generating stations entergy wholesale commodities includes the ownership of the following nuclear power plants : power plant market service year acquired location capacity - reactor type license expiration .

### Source table (indices preserved)

```json
[
  [
    "power plant",
    "market",
    "in service year",
    "acquired",
    "location",
    "capacity - reactor type",
    "license expiration date"
  ],
  [
    "pilgrim ( a )",
    "is0-ne",
    "1972",
    "july 1999",
    "plymouth ma",
    "688 mw - boiling water",
    "2032 ( a )"
  ],
  [
    "fitzpatrick ( b )",
    "nyiso",
    "1975",
    "nov . 2000",
    "oswego ny",
    "838 mw - boiling water",
    "2034 ( b )"
  ],
  [
    "indian point 3 ( c )",
    "nyiso",
    "1976",
    "nov . 2000",
    "buchanan ny",
    "1041 mw - pressurized water",
    "2015 ( c )"
  ],
  [
    "indian point 2 ( c )",
    "nyiso",
    "1974",
    "sept . 2001",
    "buchanan ny",
    "1028 mw - pressurized water",
    "2013 ( c )"
  ],
  [
    "vermont yankee ( d )",
    "is0-ne",
    "1972",
    "july 2002",
    "vernon vt",
    "605 mw - boiling water",
    "2032 ( d )"
  ],
  [
    "palisades ( e )",
    "miso",
    "1971",
    "apr . 2007",
    "covert mi",
    "811 mw - pressurized water",
    "2031 ( e )"
  ]
]
```

### Source post-text

[0] .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2015",
        "source_pointer": "/table/3/6",
        "quote": "2015 ( c )"
      },
      {
        "value": "2000",
        "source_pointer": "/table/3/3",
        "quote": "nov . 2000"
      }
    ]
  },
  "executed_release_value": "15",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/6",
      "referenced_text": "2015 ( c )",
      "table_header": [
        "power plant",
        "market",
        "in service year",
        "acquired",
        "location",
        "capacity - reactor type",
        "license expiration date"
      ],
      "table_row": [
        "indian point 3 ( c )",
        "nyiso",
        "1976",
        "nov . 2000",
        "buchanan ny",
        "1041 mw - pressurized water",
        "2015 ( c )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/3",
      "referenced_text": "nov . 2000",
      "table_header": [
        "power plant",
        "market",
        "in service year",
        "acquired",
        "location",
        "capacity - reactor type",
        "license expiration date"
      ],
      "table_row": [
        "indian point 3 ( c )",
        "nyiso",
        "1976",
        "nov . 2000",
        "buchanan ny",
        "1041 mw - pressurized water",
        "2015 ( c )"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2015",
        "source_pointer": "/table/3/6",
        "quote": "2015 ( c )"
      },
      {
        "value": "2000",
        "source_pointer": "/table/2/3",
        "quote": "nov . 2000"
      }
    ]
  },
  "executed_release_value": "15",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/6",
      "referenced_text": "2015 ( c )",
      "table_header": [
        "power plant",
        "market",
        "in service year",
        "acquired",
        "location",
        "capacity - reactor type",
        "license expiration date"
      ],
      "table_row": [
        "indian point 3 ( c )",
        "nyiso",
        "1976",
        "nov . 2000",
        "buchanan ny",
        "1041 mw - pressurized water",
        "2015 ( c )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/3",
      "referenced_text": "nov . 2000",
      "table_header": [
        "power plant",
        "market",
        "in service year",
        "acquired",
        "location",
        "capacity - reactor type",
        "license expiration date"
      ],
      "table_row": [
        "fitzpatrick ( b )",
        "nyiso",
        "1975",
        "nov . 2000",
        "oswego ny",
        "838 mw - boiling water",
        "2034 ( b )"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.1 | 0.12 | 0.11 | [state](model-inputs/finqa-train-5576-swap-original-A.json) |
| original | B | 0.09 | 0.09 | 0.09 | [state](model-inputs/finqa-train-5576-swap-original-B.json) |
| explicit_column | A | 0.14 | 0.11 | 0.125 | [state](model-inputs/finqa-train-5576-swap-explicit_column-A.json) |
| explicit_column | B | 0.08 | 0.08 | 0.08 | [state](model-inputs/finqa-train-5576-swap-explicit_column-B.json) |

## case-25 / finqa-train:1185

what percentage of the 2017 derivative receivable ratings were ratings equivalent to junk bonds?

Requested unit: percent. Source page: `JPM/2018/page_150.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Following the same current-year-left layout as the related JPMorgan table, 2017 junk is the right-hand BB 18% plus CCC 2%. Y takes both from that 2017 percentage column; X takes CCC 2% from the left-hand (2018) percentage column.

### Source pre-text

[0] management 2019s discussion and analysis 118 jpmorgan chase & co./2018 form 10-k equivalent to the risk of loan exposures .

[1] dre is a less extreme measure of potential credit loss than peak and is used as an input for aggregating derivative credit risk exposures with loans and other credit risk .

[2] finally , avg is a measure of the expected fair value of the firm 2019s derivative receivables at future time periods , including the benefit of collateral .

[3] avg over the total life of the derivative contract is used as the primary metric for pricing purposes and is used to calculate credit risk capital and the cva , as further described below .

[4] the fair value of the firm 2019s derivative receivables incorporates cva to reflect the credit quality of counterparties .

[5] cva is based on the firm 2019s avg to a counterparty and the counterparty 2019s credit spread in the credit derivatives market .

[6] the firm believes that active risk management is essential to controlling the dynamic credit risk in the derivatives portfolio .

[7] in addition , the firm 2019s risk management process takes into consideration the potential impact of wrong-way risk , which is broadly defined as the potential for increased correlation between the firm 2019s exposure to a counterparty ( avg ) and the counterparty 2019s credit quality .

[8] many factors may influence the nature and magnitude of these correlations over time .

[9] to the extent that these correlations are identified , the firm may adjust the cva associated with that counterparty 2019s avg .

[10] the firm risk manages exposure to changes in cva by entering into credit derivative contracts , as well as interest rate , foreign exchange , equity and commodity derivative contracts .

[11] the accompanying graph shows exposure profiles to the firm 2019s current derivatives portfolio over the next 10 years as calculated by the peak , dre and avg metrics .

[12] the three measures generally show that exposure will decline after the first year , if no new trades are added to the portfolio .

[13] exposure profile of derivatives measures december 31 , 2018 ( in billions ) the following table summarizes the ratings profile of the firm 2019s derivative receivables , including credit derivatives , net of all collateral , at the dates indicated .

[14] the ratings scale is based on the firm 2019s internal ratings , which generally correspond to the ratings as assigned by s&p and moody 2019s .

[15] ratings profile of derivative receivables .

### Source table (indices preserved)

```json
[
  [
    "rating equivalent december 31 ( in millions except ratios )",
    "rating equivalent exposure net of all collateral",
    "rating equivalent % (  % ) of exposure netof all collateral",
    "exposure net of all collateral",
    "% (  % ) of exposure netof all collateral"
  ],
  [
    "aaa/aaa to aa-/aa3",
    "$ 11831",
    "31% ( 31 % )",
    "$ 11529",
    "29% ( 29 % )"
  ],
  [
    "a+/a1 to a-/a3",
    "7428",
    "19",
    "6919",
    "17"
  ],
  [
    "bbb+/baa1 to bbb-/baa3",
    "12536",
    "32",
    "13925",
    "34"
  ],
  [
    "bb+/ba1 to b-/b3",
    "6373",
    "16",
    "7397",
    "18"
  ],
  [
    "ccc+/caa1 and below",
    "723",
    "2",
    "645",
    "2"
  ],
  [
    "total",
    "$ 38891",
    "100% ( 100 % )",
    "$ 40415",
    "100% ( 100 % )"
  ]
]
```

### Source post-text

[0] as previously noted , the firm uses collateral agreements to mitigate counterparty credit risk .

[1] the percentage of the firm 2019s over-the-counter derivative transactions subject to collateral agreements 2014 excluding foreign exchange spot trades , which are not typically covered by collateral agreements due to their short maturity and centrally cleared trades that are settled daily 2014 was approximately 90% ( 90 % ) at both december 31 , 2018 , and december 31 , 2017. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "percent",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "18",
        "source_pointer": "/table/4/4",
        "quote": "18"
      },
      {
        "value": "2",
        "source_pointer": "/table/5/4",
        "quote": "2"
      }
    ]
  },
  "executed_release_value": "20",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/4",
      "referenced_text": "18",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "bb+/ba1 to b-/b3",
        "6373",
        "16",
        "7397",
        "18"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/5/4",
      "referenced_text": "2",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "ccc+/caa1 and below",
        "723",
        "2",
        "645",
        "2"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "percent",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "18",
        "source_pointer": "/table/4/4",
        "quote": "18"
      },
      {
        "value": "2",
        "source_pointer": "/table/5/2",
        "quote": "2"
      }
    ]
  },
  "executed_release_value": "20",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/4",
      "referenced_text": "18",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "bb+/ba1 to b-/b3",
        "6373",
        "16",
        "7397",
        "18"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/5/2",
      "referenced_text": "2",
      "table_header": [
        "rating equivalent december 31 ( in millions except ratios )",
        "rating equivalent exposure net of all collateral",
        "rating equivalent % (  % ) of exposure netof all collateral",
        "exposure net of all collateral",
        "% (  % ) of exposure netof all collateral"
      ],
      "table_row": [
        "ccc+/caa1 and below",
        "723",
        "2",
        "645",
        "2"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.47 | 0.49 | 0.48 | [state](model-inputs/finqa-train-1185-swap-original-A.json) |
| original | B | 0.46 | 0.52 | 0.49 | [state](model-inputs/finqa-train-1185-swap-original-B.json) |
| explicit_column | A | 0.51 | 0.55 | 0.53 | [state](model-inputs/finqa-train-1185-swap-explicit_column-A.json) |
| explicit_column | B | 0.47 | 0.51 | 0.49 | [state](model-inputs/finqa-train-1185-swap-explicit_column-B.json) |

## case-26 / finqa-train:3818

what was the change in unrecognized tax benefits between 2008 and 2009?

Requested unit: millions of USD. Source page: `IP/2009/page_83.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=A, Y=B.

Returned rationale: Change from 2008 to 2009 is December 31, 2009 (-308) versus -435. X uses December 31, 2008; Y uses January 1, 2009, the same opening stock.

### Source pre-text

[0] deferred tax assets and liabilities are recorded in the accompanying consolidated balance sheet under the captions deferred income tax assets , deferred charges and other assets , other accrued liabilities and deferred income taxes .

[1] the decrease in 2009 in deferred tax assets principally relates to the tax impact of changes in recorded qualified pension liabilities , minimum tax credit utilization and an increase in the valuation allowance .

[2] the decrease in deferred income tax liabilities principally relates to less tax depreciation taken on the company 2019s assets purchased in 2009 .

[3] the valuation allowance for deferred tax assets as of december 31 , 2008 was $ 72 million .

[4] the net change in the total valuation allowance for the year ended december 31 , 2009 , was an increase of $ 274 million .

[5] the increase of $ 274 million consists primarily of : ( 1 ) $ 211 million related to the company 2019s french operations , including a valuation allowance of $ 55 million against net deferred tax assets from current year operations and $ 156 million recorded in the second quarter of 2009 for the establishment of a valuation allowance against previously recorded deferred tax assets , ( 2 ) $ 10 million for net deferred tax assets arising from the company 2019s united king- dom current year operations , and ( 3 ) $ 47 million related to a reduction of previously recorded u.s .

[6] state deferred tax assets , including $ 15 million recorded in the fourth quarter of 2009 for louisiana recycling credits .

[7] the effect on the company 2019s effec- tive tax rate of the aforementioned $ 211 million and $ 10 million is included in the line item 201ctax rate and permanent differences on non-u.s .

[8] earnings . 201d international paper adopted the provisions of new guidance under asc 740 , 201cincome taxes , 201d on jan- uary 1 , 2007 related to uncertain tax positions .

[9] as a result of the implementation of this new guidance , the company recorded a charge to the beginning balance of retained earnings of $ 94 million , which was accounted for as a reduction to the january 1 , 2007 balance of retained earnings .

[10] a reconciliation of the beginning and ending amount of unrecognized tax benefits for the year ending december 31 , 2009 and 2008 is as follows : in millions 2009 2008 2007 .

### Source table (indices preserved)

```json
[
  [
    "in millions",
    "2009",
    "2008",
    "2007"
  ],
  [
    "balance at january 1",
    "$ -435 ( 435 )",
    "$ -794 ( 794 )",
    "-919 ( 919 )"
  ],
  [
    "additions based on tax positions related to current year",
    "-28 ( 28 )",
    "-14 ( 14 )",
    "-12 ( 12 )"
  ],
  [
    "additions for tax positions of prior years",
    "-82 ( 82 )",
    "-66 ( 66 )",
    "-30 ( 30 )"
  ],
  [
    "reductions for tax positions of prior years",
    "72",
    "67",
    "74"
  ],
  [
    "settlements",
    "174",
    "352",
    "112"
  ],
  [
    "expiration of statutes of limitations",
    "2",
    "3",
    "5"
  ],
  [
    "currency translation adjustment",
    "-11 ( 11 )",
    "17",
    "-24 ( 24 )"
  ],
  [
    "balance at december 31",
    "$ -308 ( 308 )",
    "$ -435 ( 435 )",
    "$ -794 ( 794 )"
  ]
]
```

### Source post-text

[0] included in the balance at december 31 , 2009 and 2008 are $ 56 million and $ 9 million , respectively , for tax positions for which the ultimate benefits are highly certain , but for which there is uncertainty about the timing of such benefits .

[1] however , except for the possible effect of any penalties , any dis- allowance that would change the timing of these benefits would not affect the annual effective tax rate , but would accelerate the payment of cash to the taxing authority to an earlier period .

[2] the company accrues interest on unrecognized tax benefits as a component of interest expense .

[3] penal- ties , if incurred , are recognized as a component of income tax expense .

[4] the company had approx- imately $ 95 million and $ 74 million accrued for the payment of estimated interest and penalties asso- ciated with unrecognized tax benefits at december 31 , 2009 and 2008 , respectively .

[5] the major jurisdictions where the company files income tax returns are the united states , brazil , france , poland and russia .

[6] generally , tax years 2002 through 2009 remain open and subject to examina- tion by the relevant tax authorities .

[7] the company is typically engaged in various tax examinations at any given time , both in the united states and overseas .

[8] currently , the company is engaged in discussions with the u.s .

[9] internal revenue service regarding the examination of tax years 2006 and 2007 .

[10] as a result of these discussions , other pending tax audit settle- ments , and the expiration of statutes of limitation , the company currently estimates that the amount of unrecognized tax benefits could be reduced by up to $ 125 million during the next twelve months .

[11] during 2009 , unrecognized tax benefits decreased by $ 127 million .

[12] while the company believes that it is adequately accrued for possible audit adjustments , the final resolution of these examinations cannot be determined at this time and could result in final settlements that differ from current estimates .

[13] the company 2019s 2009 income tax provision of $ 469 million included $ 279 million related to special items and other charges , consisting of a $ 534 million tax benefit related to restructuring and other charges , a $ 650 million tax expense for the alternative fuel mixture credit , and $ 163 million of tax-related adjustments including a $ 156 million tax expense to establish a valuation allowance for net operating loss carryforwards in france , a $ 26 million tax benefit for the effective settlement of federal tax audits , a $ 15 million tax expense to establish a valuation allow- ance for louisiana recycling credits , and $ 18 million of other income tax adjustments .

[14] excluding the impact of special items , the tax provision was .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "-308",
        "source_pointer": "/table/8/1",
        "quote": "$ -308 ( 308 )"
      },
      {
        "value": "-435",
        "source_pointer": "/table/8/2",
        "quote": "$ -435 ( 435 )"
      }
    ]
  },
  "executed_release_value": "127",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/8/1",
      "referenced_text": "$ -308 ( 308 )",
      "table_header": [
        "in millions",
        "2009",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at december 31",
        "$ -308 ( 308 )",
        "$ -435 ( 435 )",
        "$ -794 ( 794 )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/8/2",
      "referenced_text": "$ -435 ( 435 )",
      "table_header": [
        "in millions",
        "2009",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at december 31",
        "$ -308 ( 308 )",
        "$ -435 ( 435 )",
        "$ -794 ( 794 )"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "-308",
        "source_pointer": "/table/8/1",
        "quote": "$ -308 ( 308 )"
      },
      {
        "value": "-435",
        "source_pointer": "/table/1/1",
        "quote": "$ -435 ( 435 )"
      }
    ]
  },
  "executed_release_value": "127",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/8/1",
      "referenced_text": "$ -308 ( 308 )",
      "table_header": [
        "in millions",
        "2009",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at december 31",
        "$ -308 ( 308 )",
        "$ -435 ( 435 )",
        "$ -794 ( 794 )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ -435 ( 435 )",
      "table_header": [
        "in millions",
        "2009",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at january 1",
        "$ -435 ( 435 )",
        "$ -794 ( 794 )",
        "-919 ( 919 )"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.9 | 0.9 | 0.9 | [state](model-inputs/finqa-train-3818-swap-original-A.json) |
| original | B | 0.52 | 0.48 | 0.50 | [state](model-inputs/finqa-train-3818-swap-original-B.json) |
| explicit_column | A | 0.91 | 0.9 | 0.905 | [state](model-inputs/finqa-train-3818-swap-explicit_column-A.json) |
| explicit_column | B | 0.49 | 0.55 | 0.52 | [state](model-inputs/finqa-train-3818-swap-explicit_column-B.json) |

## case-27 / finqa-train:3606

what is the net change in unrecognized tax in 2010?

Requested unit: millions of USD. Source page: `AON/2010/page_100.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: The 2010 unrecognized-tax change is December 31, 2010 (100) versus 77. X uses December 31, 2009; Y uses January 1, 2010, the same opening stock.

### Source pre-text

[0] remitted to the u.s .

[1] due to foreign tax credits and exclusions that may become available at the time of remittance .

[2] at december 31 , 2010 , aon had domestic federal operating loss carryforwards of $ 56 million that will expire at various dates from 2011 to 2024 , state operating loss carryforwards of $ 610 million that will expire at various dates from 2011 to 2031 , and foreign operating and capital loss carryforwards of $ 720 million and $ 251 million , respectively , nearly all of which are subject to indefinite carryforward .

[3] unrecognized tax provisions the following is a reconciliation of the company 2019s beginning and ending amount of unrecognized tax benefits ( in millions ) : .

### Source table (indices preserved)

```json
[
  [
    "",
    "2010",
    "2009"
  ],
  [
    "balance at january 1",
    "$ 77",
    "$ 86"
  ],
  [
    "additions based on tax positions related to the current year",
    "7",
    "2"
  ],
  [
    "additions for tax positions of prior years",
    "4",
    "5"
  ],
  [
    "reductions for tax positions of prior years",
    "-7 ( 7 )",
    "-11 ( 11 )"
  ],
  [
    "settlements",
    "-1 ( 1 )",
    "-10 ( 10 )"
  ],
  [
    "lapse of statute of limitations",
    "-5 ( 5 )",
    "-3 ( 3 )"
  ],
  [
    "acquisitions",
    "26",
    "6"
  ],
  [
    "foreign currency translation",
    "-1 ( 1 )",
    "2"
  ],
  [
    "balance at december 31",
    "$ 100",
    "$ 77"
  ]
]
```

### Source post-text

[0] as of december 31 , 2010 , $ 85 million of unrecognized tax benefits would impact the effective tax rate if recognized .

[1] aon does not expect the unrecognized tax positions to change significantly over the next twelve months , except for a potential reduction of unrecognized tax benefits in the range of $ 10-$ 15 million relating to anticipated audit settlements .

[2] the company recognizes penalties and interest related to unrecognized income tax benefits in its provision for income taxes .

[3] aon accrued potential penalties of less than $ 1 million during each of 2010 , 2009 and 2008 .

[4] aon accrued interest of less than $ 1 million in 2010 , $ 2 million during 2009 and less than $ 1 million in 2008 .

[5] aon has recorded a liability for penalties of $ 5 million and for interest of $ 18 million for both december 31 , 2010 and 2009 .

[6] aon and its subsidiaries file income tax returns in the u.s .

[7] federal jurisdiction as well as various state and international jurisdictions .

[8] aon has substantially concluded all u.s .

[9] federal income tax matters for years through 2006 .

[10] material u.s .

[11] state and local income tax jurisdiction examinations have been concluded for years through 2002 .

[12] aon has concluded income tax examinations in its primary international jurisdictions through 2004. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "100",
        "source_pointer": "/table/9/1",
        "quote": "$ 100"
      },
      {
        "value": "77",
        "source_pointer": "/table/1/1",
        "quote": "$ 77"
      }
    ]
  },
  "executed_release_value": "23",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/9/1",
      "referenced_text": "$ 100",
      "table_header": [
        "",
        "2010",
        "2009"
      ],
      "table_row": [
        "balance at december 31",
        "$ 100",
        "$ 77"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 77",
      "table_header": [
        "",
        "2010",
        "2009"
      ],
      "table_row": [
        "balance at january 1",
        "$ 77",
        "$ 86"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "100",
        "source_pointer": "/table/9/1",
        "quote": "$ 100"
      },
      {
        "value": "77",
        "source_pointer": "/table/9/2",
        "quote": "$ 77"
      }
    ]
  },
  "executed_release_value": "23",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/9/1",
      "referenced_text": "$ 100",
      "table_header": [
        "",
        "2010",
        "2009"
      ],
      "table_row": [
        "balance at december 31",
        "$ 100",
        "$ 77"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/9/2",
      "referenced_text": "$ 77",
      "table_header": [
        "",
        "2010",
        "2009"
      ],
      "table_row": [
        "balance at december 31",
        "$ 100",
        "$ 77"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.84 | 0.84 | 0.84 | [state](model-inputs/finqa-train-3606-swap-original-A.json) |
| original | B | 0.89 | 0.9 | 0.895 | [state](model-inputs/finqa-train-3606-swap-original-B.json) |
| explicit_column | A | 0.88 | 0.91 | 0.895 | [state](model-inputs/finqa-train-3606-swap-explicit_column-A.json) |
| explicit_column | B | 0.92 | 0.93 | 0.925 | [state](model-inputs/finqa-train-3606-swap-explicit_column-B.json) |

## case-28 / finqa-train:6217

what is the net change in warranty liability during 2017?

Requested unit: millions of USD. Source page: `CAT/2017/page_136.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=A, Y=B.

Returned rationale: The 2017 warranty change is December 31, 2017 (1419) versus 1258. X uses January 1, 2017; Y uses December 31, 2016, the same opening stock.

### Source pre-text

[0] 2017 form 10-k | 115 and $ 1088 million , respectively , were primarily comprised of loans to dealers , and the spc 2019s liabilities of $ 1106 million and $ 1087 million , respectively , were primarily comprised of commercial paper .

[1] the assets of the spc are not available to pay cat financial 2019s creditors .

[2] cat financial may be obligated to perform under the guarantee if the spc experiences losses .

[3] no loss has been experienced or is anticipated under this loan purchase agreement .

[4] cat financial is party to agreements in the normal course of business with selected customers and caterpillar dealers in which they commit to provide a set dollar amount of financing on a pre- approved basis .

[5] they also provide lines of credit to certain customers and caterpillar dealers , of which a portion remains unused as of the end of the period .

[6] commitments and lines of credit generally have fixed expiration dates or other termination clauses .

[7] it has been cat financial 2019s experience that not all commitments and lines of credit will be used .

[8] management applies the same credit policies when making commitments and granting lines of credit as it does for any other financing .

[9] cat financial does not require collateral for these commitments/ lines , but if credit is extended , collateral may be required upon funding .

[10] the amount of the unused commitments and lines of credit for dealers as of december 31 , 2017 and 2016 was $ 10993 million and $ 12775 million , respectively .

[11] the amount of the unused commitments and lines of credit for customers as of december 31 , 2017 and 2016 was $ 3092 million and $ 3340 million , respectively .

[12] our product warranty liability is determined by applying historical claim rate experience to the current field population and dealer inventory .

[13] generally , historical claim rates are based on actual warranty experience for each product by machine model/engine size by customer or dealer location ( inside or outside north america ) .

[14] specific rates are developed for each product shipment month and are updated monthly based on actual warranty claim experience. .

### Source table (indices preserved)

```json
[
  [
    "( millions of dollars )",
    "2017",
    "2016"
  ],
  [
    "warranty liability january 1",
    "$ 1258",
    "$ 1354"
  ],
  [
    "reduction in liability ( payments )",
    "-860 ( 860 )",
    "-909 ( 909 )"
  ],
  [
    "increase in liability ( new warranties )",
    "1021",
    "813"
  ],
  [
    "warranty liability december 31",
    "$ 1419",
    "$ 1258"
  ]
]
```

### Source post-text

[0] 22 .

[1] environmental and legal matters the company is regulated by federal , state and international environmental laws governing our use , transport and disposal of substances and control of emissions .

[2] in addition to governing our manufacturing and other operations , these laws often impact the development of our products , including , but not limited to , required compliance with air emissions standards applicable to internal combustion engines .

[3] we have made , and will continue to make , significant research and development and capital expenditures to comply with these emissions standards .

[4] we are engaged in remedial activities at a number of locations , often with other companies , pursuant to federal and state laws .

[5] when it is probable we will pay remedial costs at a site , and those costs can be reasonably estimated , the investigation , remediation , and operating and maintenance costs are accrued against our earnings .

[6] costs are accrued based on consideration of currently available data and information with respect to each individual site , including available technologies , current applicable laws and regulations , and prior remediation experience .

[7] where no amount within a range of estimates is more likely , we accrue the minimum .

[8] where multiple potentially responsible parties are involved , we consider our proportionate share of the probable costs .

[9] in formulating the estimate of probable costs , we do not consider amounts expected to be recovered from insurance companies or others .

[10] we reassess these accrued amounts on a quarterly basis .

[11] the amount recorded for environmental remediation is not material and is included in accrued expenses .

[12] we believe there is no more than a remote chance that a material amount for remedial activities at any individual site , or at all the sites in the aggregate , will be required .

[13] on january 7 , 2015 , the company received a grand jury subpoena from the u.s .

[14] district court for the central district of illinois .

[15] the subpoena requests documents and information from the company relating to , among other things , financial information concerning u.s .

[16] and non-u.s .

[17] caterpillar subsidiaries ( including undistributed profits of non-u.s .

[18] subsidiaries and the movement of cash among u.s .

[19] and non-u.s .

[20] subsidiaries ) .

[21] the company has received additional subpoenas relating to this investigation requesting additional documents and information relating to , among other things , the purchase and resale of replacement parts by caterpillar inc .

[22] and non-u.s .

[23] caterpillar subsidiaries , dividend distributions of certain non-u.s .

[24] caterpillar subsidiaries , and caterpillar sarl and related structures .

[25] on march 2-3 , 2017 , agents with the department of commerce , the federal deposit insurance corporation and the internal revenue service executed search and seizure warrants at three facilities of the company in the peoria , illinois area , including its former corporate headquarters .

[26] the warrants identify , and agents seized , documents and information related to , among other things , the export of products from the united states , the movement of products between the united states and switzerland , the relationship between caterpillar inc .

[27] and caterpillar sarl , and sales outside the united states .

[28] it is the company 2019s understanding that the warrants , which concern both tax and export activities , are related to the ongoing grand jury investigation .

[29] the company is continuing to cooperate with this investigation .

[30] the company is unable to predict the outcome or reasonably estimate any potential loss ; however , we currently believe that this matter will not have a material adverse effect on the company 2019s consolidated results of operations , financial position or liquidity .

[31] on march 20 , 2014 , brazil 2019s administrative council for economic defense ( cade ) published a technical opinion which named 18 companies and over 100 individuals as defendants , including two subsidiaries of caterpillar inc. , mge - equipamentos e servi e7os ferrovi e1rios ltda .

[32] ( mge ) and caterpillar brasil ltda .

[33] the publication of the technical opinion opened cade 2019s official administrative investigation into allegations that the defendants participated in anticompetitive bid activity for the construction and maintenance of metro and train networks in brazil .

[34] while companies cannot be .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1419",
        "source_pointer": "/table/4/1",
        "quote": "$ 1419"
      },
      {
        "value": "1258",
        "source_pointer": "/table/1/1",
        "quote": "$ 1258"
      }
    ]
  },
  "executed_release_value": "161",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/1",
      "referenced_text": "$ 1419",
      "table_header": [
        "( millions of dollars )",
        "2017",
        "2016"
      ],
      "table_row": [
        "warranty liability december 31",
        "$ 1419",
        "$ 1258"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 1258",
      "table_header": [
        "( millions of dollars )",
        "2017",
        "2016"
      ],
      "table_row": [
        "warranty liability january 1",
        "$ 1258",
        "$ 1354"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1419",
        "source_pointer": "/table/4/1",
        "quote": "$ 1419"
      },
      {
        "value": "1258",
        "source_pointer": "/table/4/2",
        "quote": "$ 1258"
      }
    ]
  },
  "executed_release_value": "161",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/1",
      "referenced_text": "$ 1419",
      "table_header": [
        "( millions of dollars )",
        "2017",
        "2016"
      ],
      "table_row": [
        "warranty liability december 31",
        "$ 1419",
        "$ 1258"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/4/2",
      "referenced_text": "$ 1258",
      "table_header": [
        "( millions of dollars )",
        "2017",
        "2016"
      ],
      "table_row": [
        "warranty liability december 31",
        "$ 1419",
        "$ 1258"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.93 | 0.93 | 0.93 | [state](model-inputs/finqa-train-6217-swap-original-A.json) |
| original | B | 0.83 | 0.84 | 0.835 | [state](model-inputs/finqa-train-6217-swap-original-B.json) |
| explicit_column | A | 0.95 | 0.95 | 0.95 | [state](model-inputs/finqa-train-6217-swap-explicit_column-A.json) |
| explicit_column | B | 0.91 | 0.92 | 0.915 | [state](model-inputs/finqa-train-6217-swap-explicit_column-B.json) |

## case-29 / finqa-train:2350

what is the change in unrecognized tax benefits between 2007 and 2008 in millions?

Requested unit: millions of USD. Source page: `ZBH/2008/page_83.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: The 2007-to-2008 unrecognized-tax change is December 31, 2008 (129.5) versus 135.2. X uses January 1, 2008; Y uses December 31, 2007, the same opening stock.

### Source pre-text

[0] reinvested for continued use in foreign operations .

[1] if the total undistributed earnings of foreign subsidiaries were remitted , a significant amount of the additional tax would be offset by the allowable foreign tax credits .

[2] it is not practical for us to determine the additional tax of remitting these earnings .

[3] in september 2007 , we reached a settlement with the united states department of justice to resolve an investigation into financial relationships between major orthopaedic manufacturers and consulting orthopaedic surgeons .

[4] under the terms of the settlement , we paid a civil settlement amount of $ 169.5 million and we recorded an expense in that amount .

[5] at the time , no tax benefit was recorded related to the settlement expense due to the uncertainty as to the tax treatment .

[6] during the third quarter of 2008 , we reached an agreement with the u.s .

[7] internal revenue service ( irs ) confirming the deductibility of a portion of the settlement payment .

[8] as a result , during 2008 we recorded a current tax benefit of $ 31.7 million .

[9] in june 2006 , the financial accounting standards board ( fasb ) issued interpretation no .

[10] 48 , accounting for uncertainty in income taxes 2013 an interpretation of fasb statement no .

[11] 109 , accounting for income taxes ( fin 48 ) .

[12] fin 48 addresses the determination of whether tax benefits claimed or expected to be claimed on a tax return should be recorded in the financial statements .

[13] under fin 48 , we may recognize the tax benefit from an uncertain tax position only if it is more likely than not that the tax position will be sustained on examination by the taxing authorities , based on the technical merits of the position .

[14] the tax benefits recognized in the financial statements from such a position should be measured based on the largest benefit that has a greater than fifty percent likelihood of being realized upon ultimate settlement .

[15] fin 48 also provides guidance on derecognition , classification , interest and penalties on income taxes , accounting in interim periods and requires increased disclosures .

[16] we adopted fin 48 on january 1 , 2007 .

[17] prior to the adoption of fin 48 we had a long term tax liability for expected settlement of various federal , state and foreign income tax liabilities that was reflected net of the corollary tax impact of these expected settlements of $ 102.1 million , as well as a separate accrued interest liability of $ 1.7 million .

[18] as a result of the adoption of fin 48 , we are required to present the different components of such liability on a gross basis versus the historical net presentation .

[19] the adoption resulted in the financial statement liability for unrecognized tax benefits decreasing by $ 6.4 million as of january 1 , 2007 .

[20] the adoption resulted in this decrease in the liability as well as a reduction to retained earnings of $ 4.8 million , a reduction in goodwill of $ 61.4 million , the establishment of a tax receivable of $ 58.2 million , which was recorded in other current and non-current assets on our consolidated balance sheet , and an increase in an interest/penalty payable of $ 7.9 million , all as of january 1 , 2007 .

[21] therefore , after the adoption of fin 48 , the amount of unrecognized tax benefits is $ 95.7 million as of january 1 , 2007 .

[22] as of december 31 , 2008 , the amount of unrecognized tax benefits is $ 129.5 million .

[23] of this amount , $ 45.5 million would impact our effective tax rate if recognized .

[24] $ 38.2 million of the $ 129.5 million liability for unrecognized tax benefits relate to tax positions of acquired entities taken prior to their acquisition by us .

[25] under fas 141 ( r ) , if these liabilities are settled for different amounts , they will affect the income tax expense in the period of reversal or settlement .

[26] the following is a tabular reconciliation of the total amounts of unrecognized tax benefits ( in millions ) : .

### Source table (indices preserved)

```json
[
  [
    "",
    "2008",
    "2007"
  ],
  [
    "balance at january 1",
    "$ 135.2",
    "$ 95.7"
  ],
  [
    "increases related to prior periods",
    "12.1",
    "27.4"
  ],
  [
    "decreases related to prior periods",
    "-32.0 ( 32.0 )",
    "-5.5 ( 5.5 )"
  ],
  [
    "increases related to current period",
    "15.8",
    "21.9"
  ],
  [
    "decreases related to settlements with taxing authorities",
    "-1.3 ( 1.3 )",
    "-1.3 ( 1.3 )"
  ],
  [
    "decreases related to lapse of statue of limitations",
    "-0.3 ( 0.3 )",
    "-3.0 ( 3.0 )"
  ],
  [
    "balance at december 31",
    "$ 129.5",
    "$ 135.2"
  ]
]
```

### Source post-text

[0] we recognize accrued interest and penalties related to unrecognized tax benefits in income tax expense in the consolidated statements of earnings , which is consistent with the recognition of these items in prior reporting periods .

[1] as of december 31 , 2007 , we recorded a liability of $ 19.6 million for accrued interest and penalties , of which $ 14.7 million would impact our effective tax rate , if recognized .

[2] the amount of this liability is $ 22.9 million as of december 31 , 2008 .

[3] of this amount , $ 17.1 million would impact our effective tax rate , if recognized .

[4] we expect that the amount of tax liability for unrecognized tax benefits will change in the next twelve months ; however , we do not expect these changes will have a significant impact on our results of operations or financial position .

[5] the u.s .

[6] federal statute of limitations remains open for the year 2003 and onward .

[7] the u.s .

[8] federal returns for years 2003 and 2004 are currently under examination by the irs .

[9] on july 15 , 2008 , the irs issued its examination report .

[10] we filed a formal protest on august 15 , 2008 and requested a conference with the appeals office regarding disputed issues .

[11] although the appeals process could take several years , we do not anticipate resolution of the audit will result in any significant impact on our results of operations , financial position or cash flows .

[12] in addition , for the 1999 tax year of centerpulse , which we acquired in october 2003 , one issue remains in dispute .

[13] state income tax returns are generally subject to examination for a period of 3 to 5 years after filing of the respective return .

[14] the state impact of any federal changes remains subject to examination by various states for a period of up to one year after formal notification to the states .

[15] we have various state income tax returns in the process of examination , administrative appeals or litigation .

[16] it is z i m m e r h o l d i n g s , i n c .

[17] 2 0 0 8 f o r m 1 0 - k a n n u a l r e p o r t notes to consolidated financial statements ( continued ) %%transmsg*** transmitting job : c48761 pcn : 057000000 ***%%pcmsg|57 |00010|yes|no|02/24/2009 06:10|0|0|page is valid , no graphics -- color : d| .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "129.5",
        "source_pointer": "/table/7/1",
        "quote": "$ 129.5"
      },
      {
        "value": "135.2",
        "source_pointer": "/table/7/2",
        "quote": "$ 135.2"
      }
    ]
  },
  "executed_release_value": "-5.7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/7/1",
      "referenced_text": "$ 129.5",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at december 31",
        "$ 129.5",
        "$ 135.2"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/7/2",
      "referenced_text": "$ 135.2",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at december 31",
        "$ 129.5",
        "$ 135.2"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "129.5",
        "source_pointer": "/table/7/1",
        "quote": "$ 129.5"
      },
      {
        "value": "135.2",
        "source_pointer": "/table/1/1",
        "quote": "$ 135.2"
      }
    ]
  },
  "executed_release_value": "-5.7",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/7/1",
      "referenced_text": "$ 129.5",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at december 31",
        "$ 129.5",
        "$ 135.2"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 135.2",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at january 1",
        "$ 135.2",
        "$ 95.7"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.91 | 0.91 | 0.91 | [state](model-inputs/finqa-train-2350-swap-original-A.json) |
| original | B | 0.45 | 0.46 | 0.455 | [state](model-inputs/finqa-train-2350-swap-original-B.json) |
| explicit_column | A | 0.93 | 0.92 | 0.925 | [state](model-inputs/finqa-train-2350-swap-explicit_column-A.json) |
| explicit_column | B | 0.51 | 0.51 | 0.51 | [state](model-inputs/finqa-train-2350-swap-explicit_column-B.json) |

## case-30 / finqa-train:1868

what is the net change amount in the unrecognized tax benefits during 2012?

Requested unit: millions of USD. Source page: `SNA/2013/page_93.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=A, Y=B.

Returned rationale: The 2012 unrecognized-tax change is 6.8 versus 11.0. Y uses 2012 ending and beginning; X uses 2013 beginning, which equals the 2012 ending stock.

### Source pre-text

[0] a valuation allowance totaling $ 45.4 million , $ 43.9 million and $ 40.4 million as of 2013 , 2012 and 2011 year end , respectively , has been established for deferred income tax assets primarily related to certain subsidiary loss carryforwards that may not be realized .

[1] realization of the net deferred income tax assets is dependent on generating sufficient taxable income prior to their expiration .

[2] although realization is not assured , management believes it is more- likely-than-not that the net deferred income tax assets will be realized .

[3] the amount of the net deferred income tax assets considered realizable , however , could change in the near term if estimates of future taxable income during the carryforward period fluctuate .

[4] the following is a reconciliation of the beginning and ending amounts of unrecognized tax benefits for 2013 , 2012 and ( amounts in millions ) 2013 2012 2011 .

### Source table (indices preserved)

```json
[
  [
    "( amounts in millions )",
    "2013",
    "2012",
    "2011"
  ],
  [
    "unrecognized tax benefits at beginning of year",
    "$ 6.8",
    "$ 11.0",
    "$ 11.1"
  ],
  [
    "gross increases 2013 tax positions in prior periods",
    "1.5",
    "0.7",
    "0.5"
  ],
  [
    "gross decreases 2013 tax positions in prior periods",
    "-1.6 ( 1.6 )",
    "-4.9 ( 4.9 )",
    "-0.4 ( 0.4 )"
  ],
  [
    "gross increases 2013 tax positions in the current period",
    "0.5",
    "1.2",
    "2.8"
  ],
  [
    "settlements with taxing authorities",
    "-2.1 ( 2.1 )",
    "2013",
    "-1.2 ( 1.2 )"
  ],
  [
    "lapsing of statutes of limitations",
    "-0.5 ( 0.5 )",
    "-1.2 ( 1.2 )",
    "-1.8 ( 1.8 )"
  ],
  [
    "unrecognized tax benefits at end of year",
    "$ 4.6",
    "$ 6.8",
    "$ 11.0"
  ]
]
```

### Source post-text

[0] of the $ 4.6 million , $ 6.8 million and $ 11.0 million of unrecognized tax benefits as of 2013 , 2012 and 2011 year end , respectively , approximately $ 4.6 million , $ 4.1 million and $ 9.1 million , respectively , would impact the effective income tax rate if recognized .

[1] interest and penalties related to unrecognized tax benefits are recorded in income tax expense .

[2] during 2013 and 2012 , the company reversed a net $ 0.6 million and $ 0.5 million , respectively , of interest and penalties to income associated with unrecognized tax benefits .

[3] as of 2013 , 2012 and 2011 year end , the company has provided for $ 0.9 million , $ 1.6 million and $ 1.6 million , respectively , of accrued interest and penalties related to unrecognized tax benefits .

[4] the unrecognized tax benefits and related accrued interest and penalties are included in 201cother long-term liabilities 201d on the accompanying consolidated balance sheets .

[5] snap-on and its subsidiaries file income tax returns in the united states and in various state , local and foreign jurisdictions .

[6] it is reasonably possible that certain unrecognized tax benefits may either be settled with taxing authorities or the statutes of limitations for such items may lapse within the next 12 months , causing snap-on 2019s gross unrecognized tax benefits to decrease by a range of zero to $ 1.1 million .

[7] over the next 12 months , snap-on anticipates taking certain tax positions on various tax returns for which the related tax benefit does not meet the recognition threshold .

[8] accordingly , snap-on 2019s gross unrecognized tax benefits may increase by a range of zero to $ 0.8 million over the next 12 months for uncertain tax positions expected to be taken in future tax filings .

[9] with few exceptions , snap-on is no longer subject to u.s .

[10] federal and state/local income tax examinations by tax authorities for years prior to 2008 , and snap-on is no longer subject to non-u.s .

[11] income tax examinations by tax authorities for years prior to 2006 .

[12] the undistributed earnings of all non-u.s .

[13] subsidiaries totaled $ 556.0 million , $ 492.2 million and $ 416.4 million as of 2013 , 2012 and 2011 year end , respectively .

[14] snap-on has not provided any deferred taxes on these undistributed earnings as it considers the undistributed earnings to be permanently invested .

[15] determination of the amount of unrecognized deferred income tax liability related to these earnings is not practicable .

[16] 2013 annual report 83 .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "6.8",
        "source_pointer": "/table/1/1",
        "quote": "$ 6.8"
      },
      {
        "value": "11.0",
        "source_pointer": "/table/1/2",
        "quote": "$ 11.0"
      }
    ]
  },
  "executed_release_value": "-4.2",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 6.8",
      "table_header": [
        "( amounts in millions )",
        "2013",
        "2012",
        "2011"
      ],
      "table_row": [
        "unrecognized tax benefits at beginning of year",
        "$ 6.8",
        "$ 11.0",
        "$ 11.1"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 11.0",
      "table_header": [
        "( amounts in millions )",
        "2013",
        "2012",
        "2011"
      ],
      "table_row": [
        "unrecognized tax benefits at beginning of year",
        "$ 6.8",
        "$ 11.0",
        "$ 11.1"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "6.8",
        "source_pointer": "/table/7/2",
        "quote": "$ 6.8"
      },
      {
        "value": "11.0",
        "source_pointer": "/table/1/2",
        "quote": "$ 11.0"
      }
    ]
  },
  "executed_release_value": "-4.2",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/7/2",
      "referenced_text": "$ 6.8",
      "table_header": [
        "( amounts in millions )",
        "2013",
        "2012",
        "2011"
      ],
      "table_row": [
        "unrecognized tax benefits at end of year",
        "$ 4.6",
        "$ 6.8",
        "$ 11.0"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 11.0",
      "table_header": [
        "( amounts in millions )",
        "2013",
        "2012",
        "2011"
      ],
      "table_row": [
        "unrecognized tax benefits at beginning of year",
        "$ 6.8",
        "$ 11.0",
        "$ 11.1"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.17 | 0.21 | 0.19 | [state](model-inputs/finqa-train-1868-swap-original-A.json) |
| original | B | 0.91 | 0.91 | 0.91 | [state](model-inputs/finqa-train-1868-swap-original-B.json) |
| explicit_column | A | 0.28 | 0.34 | 0.31 | [state](model-inputs/finqa-train-1868-swap-explicit_column-A.json) |
| explicit_column | B | 0.92 | 0.93 | 0.925 | [state](model-inputs/finqa-train-1868-swap-explicit_column-B.json) |

## case-31 / finqa-train:3087

what was the increase in level 3 liabilities between december 31 2009 and december 31 2008 , in millions?

Requested unit: millions of USD. Source page: `PNC/2009/page_51.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Y subtracts December 31, 2009 Level 3 liabilities (295) from December 31, 2008 Level 3 liabilities (22). X instead cites the 2009 '22%' of total assets at fair value, a different metric.

### Source pre-text

[0] pricing the loans .

[1] when available , valuation assumptions included observable inputs based on whole loan sales .

[2] adjustments are made to these assumptions to account for situations when uncertainties exist , including market conditions and liquidity .

[3] credit risk is included as part of our valuation process for these loans by considering expected rates of return for market participants for similar loans in the marketplace .

[4] based on the significance of unobservable inputs , we classify this portfolio as level 3 .

[5] equity investments the valuation of direct and indirect private equity investments requires significant management judgment due to the absence of quoted market prices , inherent lack of liquidity and the long-term nature of such investments .

[6] the carrying values of direct and affiliated partnership interests reflect the expected exit price and are based on various techniques including publicly traded price , multiples of adjusted earnings of the entity , independent appraisals , anticipated financing and sale transactions with third parties , or the pricing used to value the entity in a recent financing transaction .

[7] in september 2009 , the fasb issued asu 2009-12 2013 fair value measurements and disclosures ( topic 820 ) 2013 investments in certain entities that calculate net asset value per share ( or its equivalent ) .

[8] based on the guidance , we value indirect investments in private equity funds based on net asset value as provided in the financial statements that we receive from their managers .

[9] due to the time lag in our receipt of the financial information and based on a review of investments and valuation techniques applied , adjustments to the manager-provided value are made when available recent portfolio company information or market information indicates a significant change in value from that provided by the manager of the fund .

[10] these investments are classified as level 3 .

[11] customer resale agreements we account for structured resale agreements , which are economically hedged using free-standing financial derivatives , at fair value .

[12] the fair value for structured resale agreements is determined using a model which includes observable market data such as interest rates as inputs .

[13] readily observable market inputs to this model can be validated to external sources , including yield curves , implied volatility or other market-related data .

[14] these instruments are classified as level 2 .

[15] blackrock series c preferred stock effective february 27 , 2009 , we elected to account for the approximately 2.9 million shares of the blackrock series c preferred stock received in a stock exchange with blackrock at fair value .

[16] the series c preferred stock economically hedges the blackrock ltip liability that is accounted for as a derivative .

[17] the fair value of the series c preferred stock is determined using a third-party modeling approach , which includes both observable and unobservable inputs .

[18] this approach considers expectations of a default/liquidation event and the use of liquidity discounts based on our inability to sell the security at a fair , open market price in a timely manner .

[19] due to the significance of unobservable inputs , this security is classified as level 3 .

[20] level 3 assets and liabilities financial instruments are considered level 3 when their values are determined using pricing models , discounted cash flow methodologies or similar techniques and at least one significant model assumption or input is unobservable .

[21] level 3 assets and liabilities dollars in millions level 3 assets level 3 liabilities % (  % ) of total assets at fair value % (  % ) of total liabilities at fair value consolidated assets consolidated liabilities .

### Source table (indices preserved)

```json
[
  [
    "dollars in millions",
    "total level 3 assets",
    "total level 3 liabilities",
    "% (  % ) of total assets at fair value",
    "% (  % ) of total liabilities at fair value",
    "% (  % ) of consolidated assets",
    "% (  % ) of consolidated liabilities",
    ""
  ],
  [
    "december 31 2009",
    "$ 14151",
    "$ 295",
    "22% ( 22 % )",
    "6% ( 6 % )",
    "5% ( 5 % )",
    "< 1",
    "% (  % )"
  ],
  [
    "december 31 2008",
    "7012",
    "22",
    "19% ( 19 % )",
    "< 1% ( 1 % )",
    "2% ( 2 % )",
    "< 1% ( 1 % )",
    ""
  ]
]
```

### Source post-text

[0] during 2009 , securities transferred into level 3 from level 2 exceeded securities transferred out by $ 4.4 billion .

[1] total securities measured at fair value and classified in level 3 at december 31 , 2009 and december 31 , 2008 included securities available for sale and trading securities consisting primarily of non-agency residential mortgage-backed securities and asset- backed securities where management determined that the volume and level of activity for these assets had significantly decreased .

[2] there have been no recent new 201cprivate label 201d issues in the residential mortgage-backed securities market .

[3] the lack of relevant market activity for these securities resulted in management modifying its valuation methodology for the instruments transferred in 2009 .

[4] other level 3 assets include certain commercial mortgage loans held for sale , certain equity securities , auction rate securities , corporate debt securities , private equity investments , residential mortgage servicing rights and other assets. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "295",
        "source_pointer": "/table/1/2",
        "quote": "$ 295"
      },
      {
        "value": "22",
        "source_pointer": "/table/2/2",
        "quote": "22"
      }
    ]
  },
  "executed_release_value": "273",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 295",
      "table_header": [
        "dollars in millions",
        "total level 3 assets",
        "total level 3 liabilities",
        "% (  % ) of total assets at fair value",
        "% (  % ) of total liabilities at fair value",
        "% (  % ) of consolidated assets",
        "% (  % ) of consolidated liabilities",
        ""
      ],
      "table_row": [
        "december 31 2009",
        "$ 14151",
        "$ 295",
        "22% ( 22 % )",
        "6% ( 6 % )",
        "5% ( 5 % )",
        "< 1",
        "% (  % )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "22",
      "table_header": [
        "dollars in millions",
        "total level 3 assets",
        "total level 3 liabilities",
        "% (  % ) of total assets at fair value",
        "% (  % ) of total liabilities at fair value",
        "% (  % ) of consolidated assets",
        "% (  % ) of consolidated liabilities",
        ""
      ],
      "table_row": [
        "december 31 2008",
        "7012",
        "22",
        "19% ( 19 % )",
        "< 1% ( 1 % )",
        "2% ( 2 % )",
        "< 1% ( 1 % )",
        ""
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "295",
        "source_pointer": "/table/1/2",
        "quote": "$ 295"
      },
      {
        "value": "22",
        "source_pointer": "/table/1/3",
        "quote": "22% ( 22 % )"
      }
    ]
  },
  "executed_release_value": "273",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "$ 295",
      "table_header": [
        "dollars in millions",
        "total level 3 assets",
        "total level 3 liabilities",
        "% (  % ) of total assets at fair value",
        "% (  % ) of total liabilities at fair value",
        "% (  % ) of consolidated assets",
        "% (  % ) of consolidated liabilities",
        ""
      ],
      "table_row": [
        "december 31 2009",
        "$ 14151",
        "$ 295",
        "22% ( 22 % )",
        "6% ( 6 % )",
        "5% ( 5 % )",
        "< 1",
        "% (  % )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/3",
      "referenced_text": "22% ( 22 % )",
      "table_header": [
        "dollars in millions",
        "total level 3 assets",
        "total level 3 liabilities",
        "% (  % ) of total assets at fair value",
        "% (  % ) of total liabilities at fair value",
        "% (  % ) of consolidated assets",
        "% (  % ) of consolidated liabilities",
        ""
      ],
      "table_row": [
        "december 31 2009",
        "$ 14151",
        "$ 295",
        "22% ( 22 % )",
        "6% ( 6 % )",
        "5% ( 5 % )",
        "< 1",
        "% (  % )"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.97 | 0.97 | 0.97 | [state](model-inputs/finqa-train-3087-swap-original-A.json) |
| original | B | 0.17 | 0.21 | 0.19 | [state](model-inputs/finqa-train-3087-swap-original-B.json) |
| explicit_column | A | 0.97 | 0.97 | 0.97 | [state](model-inputs/finqa-train-3087-swap-explicit_column-A.json) |
| explicit_column | B | 0.1 | 0.12 | 0.11 | [state](model-inputs/finqa-train-3087-swap-explicit_column-B.json) |

## case-32 / finqa-train:110

what was the net change in millions in unrecognized tax benefits from 2015 to 2016?

Requested unit: millions of USD. Source page: `AES/2017/page_168.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Change from 2015 to 2016 is 352 versus 2015 ending 364. Y uses December 31, 2016; X uses January 1, 2017, the same 2016 ending stock.

### Source pre-text

[0] the aes corporation notes to consolidated financial statements 2014 ( continued ) december 31 , 2017 , 2016 , and 2015 the total amount of unrecognized tax benefits anticipated to result in a net decrease to unrecognized tax benefits within 12 months of december 31 , 2017 is estimated to be between $ 5 million and $ 15 million , primarily relating to statute of limitation lapses and tax exam settlements .

[1] the following is a reconciliation of the beginning and ending amounts of unrecognized tax benefits for the periods indicated ( in millions ) : .

### Source table (indices preserved)

```json
[
  [
    "december 31,",
    "2017",
    "2016",
    "2015"
  ],
  [
    "balance at january 1",
    "$ 352",
    "$ 364",
    "$ 384"
  ],
  [
    "additions for current year tax positions",
    "2014",
    "2",
    "2"
  ],
  [
    "additions for tax positions of prior years",
    "2",
    "1",
    "12"
  ],
  [
    "reductions for tax positions of prior years",
    "-5 ( 5 )",
    "-1 ( 1 )",
    "-7 ( 7 )"
  ],
  [
    "effects of foreign currency translation",
    "2014",
    "2014",
    "-3 ( 3 )"
  ],
  [
    "settlements",
    "2014",
    "-13 ( 13 )",
    "-17 ( 17 )"
  ],
  [
    "lapse of statute of limitations",
    "-1 ( 1 )",
    "-1 ( 1 )",
    "-7 ( 7 )"
  ],
  [
    "balance at december 31",
    "$ 348",
    "$ 352",
    "$ 364"
  ]
]
```

### Source post-text

[0] the company and certain of its subsidiaries are currently under examination by the relevant taxing authorities for various tax years .

[1] the company regularly assesses the potential outcome of these examinations in each of the taxing jurisdictions when determining the adequacy of the amount of unrecognized tax benefit recorded .

[2] while it is often difficult to predict the final outcome or the timing of resolution of any particular uncertain tax position , we believe we have appropriately accrued for our uncertain tax benefits .

[3] however , audit outcomes and the timing of audit settlements and future events that would impact our previously recorded unrecognized tax benefits and the range of anticipated increases or decreases in unrecognized tax benefits are subject to significant uncertainty .

[4] it is possible that the ultimate outcome of current or future examinations may exceed our provision for current unrecognized tax benefits in amounts that could be material , but cannot be estimated as of december 31 , 2017 .

[5] our effective tax rate and net income in any given future period could therefore be materially impacted .

[6] 21 .

[7] discontinued operations due to a portfolio evaluation in the first half of 2016 , management decided to pursue a strategic shift of its distribution companies in brazil , sul and eletropaulo , to reduce the company's exposure to the brazilian distribution market .

[8] eletropaulo 2014 in november 2017 , eletropaulo converted its preferred shares into ordinary shares and transitioned the listing of those shares into the novo mercado , which is a listing segment of the brazilian stock exchange with the highest standards of corporate governance .

[9] upon conversion of the preferred shares into ordinary shares , aes no longer controlled eletropaulo , but maintained significant influence over the business .

[10] as a result , the company deconsolidated eletropaulo .

[11] after deconsolidation , the company's 17% ( 17 % ) ownership interest is reflected as an equity method investment .

[12] the company recorded an after-tax loss on deconsolidation of $ 611 million , which primarily consisted of $ 455 million related to cumulative translation losses and $ 243 million related to pension losses reclassified from aocl .

[13] in december 2017 , all the remaining criteria were met for eletropaulo to qualify as a discontinued operation .

[14] therefore , its results of operations and financial position were reported as such in the consolidated financial statements for all periods presented .

[15] eletropaulo's pre-tax loss attributable to aes , including the loss on deconsolidation , for the years ended december 31 , 2017 and 2016 was $ 633 million and $ 192 million , respectively .

[16] eletropaulo's pre-tax income attributable to aes for the year ended december 31 , 2015 was $ 73 million .

[17] prior to its classification as discontinued operations , eletropaulo was reported in the brazil sbu reportable segment .

[18] sul 2014 the company executed an agreement for the sale of sul , a wholly-owned subsidiary , in june 2016 .

[19] the results of operations and financial position of sul are reported as discontinued operations in the consolidated financial statements for all periods presented .

[20] upon meeting the held-for-sale criteria , the company recognized an after-tax loss of $ 382 million comprised of a pre-tax impairment charge of $ 783 million , offset by a tax benefit of $ 266 million related to the impairment of the sul long lived assets and a tax benefit of $ 135 million for deferred taxes related to the investment in sul .

[21] prior to the impairment charge , the carrying value of the sul asset group of $ 1.6 billion was greater than its approximate fair value less costs to sell .

[22] however , the impairment charge was limited to the carrying value of the long lived assets of the sul disposal group .

[23] on october 31 , 2016 , the company completed the sale of sul and received final proceeds less costs to sell of $ 484 million , excluding contingent consideration .

[24] upon disposal of sul , the company incurred an additional after-tax .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "352",
        "source_pointer": "/table/8/2",
        "quote": "$ 352"
      },
      {
        "value": "364",
        "source_pointer": "/table/8/3",
        "quote": "$ 364"
      }
    ]
  },
  "executed_release_value": "-12",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/8/2",
      "referenced_text": "$ 352",
      "table_header": [
        "december 31,",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "balance at december 31",
        "$ 348",
        "$ 352",
        "$ 364"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/8/3",
      "referenced_text": "$ 364",
      "table_header": [
        "december 31,",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "balance at december 31",
        "$ 348",
        "$ 352",
        "$ 364"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "352",
        "source_pointer": "/table/1/1",
        "quote": "$ 352"
      },
      {
        "value": "364",
        "source_pointer": "/table/8/3",
        "quote": "$ 364"
      }
    ]
  },
  "executed_release_value": "-12",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 352",
      "table_header": [
        "december 31,",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "balance at january 1",
        "$ 352",
        "$ 364",
        "$ 384"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/8/3",
      "referenced_text": "$ 364",
      "table_header": [
        "december 31,",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "balance at december 31",
        "$ 348",
        "$ 352",
        "$ 364"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.76 | 0.74 | 0.75 | [state](model-inputs/finqa-train-110-swap-original-A.json) |
| original | B | 0.42 | 0.51 | 0.465 | [state](model-inputs/finqa-train-110-swap-original-B.json) |
| explicit_column | A | 0.91 | 0.9 | 0.905 | [state](model-inputs/finqa-train-110-swap-explicit_column-A.json) |
| explicit_column | B | 0.41 | 0.32 | 0.365 | [state](model-inputs/finqa-train-110-swap-explicit_column-B.json) |

## case-33 / finqa-train:2670

what is the net change in the balance of allowance for doubtful accounts from 2016 to 2017?

Requested unit: millions of USD. Source page: `ECL/2017/page_68.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: The 2016-to-2017 allowance change is 2017 ending 71.5 versus 67.6. X uses 2017 beginning; Y uses 2016 ending, the same opening stock.

### Source pre-text

[0] cash and cash equivalents cash equivalents include highly-liquid investments with a maturity of three months or less when purchased .

[1] accounts receivable and allowance for doubtful accounts accounts receivable are carried at the invoiced amounts , less an allowance for doubtful accounts , and generally do not bear interest .

[2] the company estimates the balance of allowance for doubtful accounts by analyzing accounts receivable balances by age and applying historical write-off and collection trend rates .

[3] the company 2019s estimates include separately providing for customer receivables based on specific circumstances and credit conditions , and when it is deemed probable that the balance is uncollectible .

[4] account balances are written off against the allowance when it is determined the receivable will not be recovered .

[5] the company 2019s allowance for doubtful accounts balance also includes an allowance for the expected return of products shipped and credits related to pricing or quantities shipped of $ 15 million , $ 14 million and $ 15 million as of december 31 , 2017 , 2016 , and 2015 , respectively .

[6] returns and credit activity is recorded directly to sales as a reduction .

[7] the following table summarizes the activity in the allowance for doubtful accounts: .

### Source table (indices preserved)

```json
[
  [
    "( millions )",
    "2017",
    "2016",
    "2015"
  ],
  [
    "beginning balance",
    "$ 67.6",
    "$ 75.3",
    "$ 77.5"
  ],
  [
    "bad debt expense",
    "17.1",
    "20.1",
    "25.8"
  ],
  [
    "write-offs",
    "-15.7 ( 15.7 )",
    "-24.6 ( 24.6 )",
    "-21.9 ( 21.9 )"
  ],
  [
    "other ( a )",
    "2.5",
    "-3.2 ( 3.2 )",
    "-6.1 ( 6.1 )"
  ],
  [
    "ending balance",
    "$ 71.5",
    "$ 67.6",
    "$ 75.3"
  ]
]
```

### Source post-text

[0] ( a ) other amounts are primarily the effects of changes in currency translations and the impact of allowance for returns and credits .

[1] inventory valuations inventories are valued at the lower of cost or net realizable value .

[2] certain u.s .

[3] inventory costs are determined on a last-in , first-out ( 201clifo 201d ) basis .

[4] lifo inventories represented 39% ( 39 % ) and 40% ( 40 % ) of consolidated inventories as of december 31 , 2017 and 2016 , respectively .

[5] all other inventory costs are determined using either the average cost or first-in , first-out ( 201cfifo 201d ) methods .

[6] inventory values at fifo , as shown in note 5 , approximate replacement cost .

[7] property , plant and equipment property , plant and equipment assets are stated at cost .

[8] merchandising and customer equipment consists principally of various dispensing systems for the company 2019s cleaning and sanitizing products , dishwashing machines and process control and monitoring equipment .

[9] certain dispensing systems capitalized by the company are accounted for on a mass asset basis , whereby equipment is capitalized and depreciated as a group and written off when fully depreciated .

[10] the company capitalizes both internal and external costs of development or purchase of computer software for internal use .

[11] costs incurred for data conversion , training and maintenance associated with capitalized software are expensed as incurred .

[12] expenditures for major renewals and improvements , which significantly extend the useful lives of existing plant and equipment , are capitalized and depreciated .

[13] expenditures for repairs and maintenance are charged to expense as incurred .

[14] upon retirement or disposition of plant and equipment , the cost and related accumulated depreciation are removed from the accounts and any resulting gain or loss is recognized in income .

[15] depreciation is charged to operations using the straight-line method over the assets 2019 estimated useful lives ranging from 5 to 40 years for buildings and leasehold improvements , 3 to 20 years for machinery and equipment , 3 to 15 years for merchandising and customer equipment and 3 to 7 years for capitalized software .

[16] the straight-line method of depreciation reflects an appropriate allocation of the cost of the assets to earnings in proportion to the amount of economic benefits obtained by the company in each reporting period .

[17] depreciation expense was $ 586 million , $ 561 million and $ 560 million for 2017 , 2016 and 2015 , respectively. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "71.5",
        "source_pointer": "/table/5/1",
        "quote": "$ 71.5"
      },
      {
        "value": "67.6",
        "source_pointer": "/table/5/2",
        "quote": "$ 67.6"
      }
    ]
  },
  "executed_release_value": "3.9",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/5/1",
      "referenced_text": "$ 71.5",
      "table_header": [
        "( millions )",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "ending balance",
        "$ 71.5",
        "$ 67.6",
        "$ 75.3"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/5/2",
      "referenced_text": "$ 67.6",
      "table_header": [
        "( millions )",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "ending balance",
        "$ 71.5",
        "$ 67.6",
        "$ 75.3"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "millions of USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "71.5",
        "source_pointer": "/table/5/1",
        "quote": "$ 71.5"
      },
      {
        "value": "67.6",
        "source_pointer": "/table/1/1",
        "quote": "$ 67.6"
      }
    ]
  },
  "executed_release_value": "3.9",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/5/1",
      "referenced_text": "$ 71.5",
      "table_header": [
        "( millions )",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "ending balance",
        "$ 71.5",
        "$ 67.6",
        "$ 75.3"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 67.6",
      "table_header": [
        "( millions )",
        "2017",
        "2016",
        "2015"
      ],
      "table_row": [
        "beginning balance",
        "$ 67.6",
        "$ 75.3",
        "$ 77.5"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.96 | 0.96 | 0.96 | [state](model-inputs/finqa-train-2670-swap-original-A.json) |
| original | B | 0.61 | 0.59 | 0.60 | [state](model-inputs/finqa-train-2670-swap-original-B.json) |
| explicit_column | A | 0.96 | 0.96 | 0.96 | [state](model-inputs/finqa-train-2670-swap-explicit_column-A.json) |
| explicit_column | B | 0.47 | 0.38 | 0.425 | [state](model-inputs/finqa-train-2670-swap-explicit_column-B.json) |

## case-34 / finqa-train:2484

considering the fourth quarter , what is the variation between the low trading stock prices during 2014 and 2015?

Requested unit: USD per share. Source page: `HWM/2015/page_72.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=B, Y=A.

Returned rationale: Pre-text gives 2015 then 2014 highs/lows; Q4 lows are 7.81 (2015) and 13.71 (2014). Y cites those two Q4 cells. X replaces Q4 2015 low with the year 2015 low, which equals the Q4 low because the annual low occurred in Q4. Header tokens are duplicated as '2015' on both year blocks.

### Source pre-text

[0] part ii item 5 .

[1] market for registrant 2019s common equity , related stockholder matters and issuer purchases of equity securities .

[2] the company 2019s common stock is listed on the new york stock exchange where it trades under the symbol aa .

[3] the company 2019s quarterly high and low trading stock prices and dividends per common share for 2015 and 2014 are shown below. .

### Source table (indices preserved)

```json
[
  [
    "quarter",
    "2015 high",
    "2015 low",
    "2015 dividend",
    "2015 high",
    "2015 low",
    "dividend"
  ],
  [
    "first",
    "$ 17.10",
    "$ 12.65",
    "$ 0.03",
    "$ 12.97",
    "$ 9.82",
    "$ 0.03"
  ],
  [
    "second",
    "14.29",
    "11.15",
    "0.03",
    "15.18",
    "12.34",
    "0.03"
  ],
  [
    "third",
    "11.23",
    "7.97",
    "0.03",
    "17.36",
    "14.56",
    "0.03"
  ],
  [
    "fourth",
    "11.18",
    "7.81",
    "0.03",
    "17.75",
    "13.71",
    "0.03"
  ],
  [
    "year",
    "17.10",
    "7.81",
    "$ 0.12",
    "17.75",
    "9.82",
    "$ 0.12"
  ]
]
```

### Source post-text

[0] the number of holders of record of common stock was approximately 10101 as of february 11 , 2016. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per share",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "13.71",
        "source_pointer": "/table/4/5",
        "quote": "13.71"
      },
      {
        "value": "7.81",
        "source_pointer": "/table/4/2",
        "quote": "7.81"
      }
    ]
  },
  "executed_release_value": "5.9",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/5",
      "referenced_text": "13.71",
      "table_header": [
        "quarter",
        "2015 high",
        "2015 low",
        "2015 dividend",
        "2015 high",
        "2015 low",
        "dividend"
      ],
      "table_row": [
        "fourth",
        "11.18",
        "7.81",
        "0.03",
        "17.75",
        "13.71",
        "0.03"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/4/2",
      "referenced_text": "7.81",
      "table_header": [
        "quarter",
        "2015 high",
        "2015 low",
        "2015 dividend",
        "2015 high",
        "2015 low",
        "dividend"
      ],
      "table_row": [
        "fourth",
        "11.18",
        "7.81",
        "0.03",
        "17.75",
        "13.71",
        "0.03"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD per share",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "13.71",
        "source_pointer": "/table/4/5",
        "quote": "13.71"
      },
      {
        "value": "7.81",
        "source_pointer": "/table/5/2",
        "quote": "7.81"
      }
    ]
  },
  "executed_release_value": "5.9",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/4/5",
      "referenced_text": "13.71",
      "table_header": [
        "quarter",
        "2015 high",
        "2015 low",
        "2015 dividend",
        "2015 high",
        "2015 low",
        "dividend"
      ],
      "table_row": [
        "fourth",
        "11.18",
        "7.81",
        "0.03",
        "17.75",
        "13.71",
        "0.03"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/5/2",
      "referenced_text": "7.81",
      "table_header": [
        "quarter",
        "2015 high",
        "2015 low",
        "2015 dividend",
        "2015 high",
        "2015 low",
        "dividend"
      ],
      "table_row": [
        "year",
        "17.10",
        "7.81",
        "$ 0.12",
        "17.75",
        "9.82",
        "$ 0.12"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.6 | 0.78 | 0.69 | [state](model-inputs/finqa-train-2484-swap-original-A.json) |
| original | B | 0.43 | 0.43 | 0.43 | [state](model-inputs/finqa-train-2484-swap-original-B.json) |
| explicit_column | A | 0.19 | 0.18 | 0.185 | [state](model-inputs/finqa-train-2484-swap-explicit_column-A.json) |
| explicit_column | B | 0.12 | 0.15 | 0.135 | [state](model-inputs/finqa-train-2484-swap-explicit_column-B.json) |

## case-35 / finqa-train:317

what is the difference between the weighted average useful lives of software and other intangible assets in the transportation and construction solutions segment , in years?

Requested unit: years. Source page: `HWM/2018/page_69.pdf`.

Returned labels: A **supported**, B **unsupported**. Original display: X=B, Y=A.

Returned rationale: Y subtracts TCS other-intangible life 16 from TCS software life 5. X takes the software 5 from Engineered Products and Solutions, a different segment that happens to use the same software life.

### Source pre-text

[0] discounted cash flow model ( dcf ) to estimate the current fair value of its reporting units when testing for impairment , as management believes forecasted cash flows are the best indicator of such fair value .

[1] a number of significant assumptions and estimates are involved in the application of the dcf model to forecast operating cash flows , including sales growth ( volumes and pricing ) , production costs , capital spending , and discount rate .

[2] most of these assumptions vary significantly among the reporting units .

[3] cash flow forecasts are generally based on approved business unit operating plans for the early years and historical relationships in later years .

[4] the wacc rate for the individual reporting units is estimated with the assistance of valuation experts .

[5] arconic would recognize an impairment charge for the amount by which the carrying amount exceeds the reporting unit 2019s fair value without exceeding the total amount of goodwill allocated to that reporting unit .

[6] in connection with the interim impairment evaluation of long-lived assets for the disks operations ( an asset group within the aen business unit ) in the second quarter of 2018 , which resulted from a decline in forecasted financial performance for the business in connection with its updated three-year strategic plan , the company also performed an interim impairment evaluation of goodwill for the aen reporting unit .

[7] the estimated fair value of the reporting unit was substantially in excess of the carrying value ; thus , there was no impairment of goodwill .

[8] goodwill impairment tests in 2017 and 2016 indicated that goodwill was not impaired for any of the company 2019s reporting units , except for the arconic forgings and extrusions ( afe ) business whose estimated fair value was lower than its carrying value .

[9] as such , arconic recorded an impairment for the full amount of goodwill in the afe reporting unit of $ 719 .

[10] the decrease in the afe fair value was primarily due to unfavorable performance that was impacting operating margins and a higher discount rate due to an increase in the risk-free rate of return , while the carrying value increased compared to prior year .

[11] other intangible assets .

[12] intangible assets with indefinite useful lives are not amortized while intangible assets with finite useful lives are amortized generally on a straight-line basis over the periods benefited .

[13] the following table details the weighted- average useful lives of software and other intangible assets by reporting segment ( numbers in years ) : .

### Source table (indices preserved)

```json
[
  [
    "",
    "software",
    "other intangible assets"
  ],
  [
    "engineered products and solutions",
    "5",
    "33"
  ],
  [
    "global rolled products",
    "5",
    "9"
  ],
  [
    "transportation and construction solutions",
    "5",
    "16"
  ]
]
```

### Source post-text

[0] revenue recognition .

[1] the company's contracts with customers are comprised of acknowledged purchase orders incorporating the company 2019s standard terms and conditions , or for larger customers , may also generally include terms under negotiated multi-year agreements .

[2] these contracts with customers typically consist of the manufacture of products which represent single performance obligations that are satisfied upon transfer of control of the product to the customer .

[3] the company produces fastening systems ; seamless rolled rings ; investment castings , including airfoils and forged jet engine components ; extruded , machined and formed aircraft parts ; aluminum sheet and plate ; integrated aluminum structural systems ; architectural extrusions ; and forged aluminum commercial vehicle wheels .

[4] transfer of control is assessed based on alternative use of the products we produce and our enforceable right to payment for performance to date under the contract terms .

[5] transfer of control and revenue recognition generally occur upon shipment or delivery of the product , which is when title , ownership and risk of loss pass to the customer and is based on the applicable shipping terms .

[6] the shipping terms vary across all businesses and depend on the product , the country of origin , and the type of transportation ( truck , train , or vessel ) .

[7] an invoice for payment is issued at time of shipment .

[8] the company 2019s objective is to have net 30-day terms .

[9] our business units set commercial terms on which arconic sells products to its customers .

[10] these terms are influenced by industry custom , market conditions , product line ( specialty versus commodity products ) , and other considerations .

[11] in certain circumstances , arconic receives advanced payments from its customers for product to be delivered in future periods .

[12] these advanced payments are recorded as deferred revenue until the product is delivered and title and risk of loss have passed to the customer in accordance with the terms of the contract .

[13] deferred revenue is included in other current liabilities and other noncurrent liabilities and deferred credits on the accompanying consolidated balance sheet .

[14] environmental matters .

[15] expenditures for current operations are expensed or capitalized , as appropriate .

[16] expenditures relating to existing conditions caused by past operations , which will not contribute to future revenues , are expensed .

[17] liabilities are recorded when remediation costs are probable and can be reasonably estimated .

[18] the liability may include costs such as site investigations , consultant fees , feasibility studies , outside contractors , and monitoring expenses .

[19] estimates are generally not discounted or reduced by potential claims for recovery .

[20] claims for recovery are recognized when probable and as agreements are reached with third parties .

[21] the estimates also include costs related to other potentially responsible parties to the extent that arconic has reason to believe such parties will not fully pay their proportionate share .

[22] the liability is continuously reviewed and adjusted to reflect current remediation progress , prospective estimates of required activity , and other factors that may be relevant , including changes in technology or regulations .

[23] litigation matters .

[24] for asserted claims and assessments , liabilities are recorded when an unfavorable outcome of a matter is .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "16",
        "source_pointer": "/table/3/2",
        "quote": "16"
      },
      {
        "value": "5",
        "source_pointer": "/table/3/1",
        "quote": "5"
      }
    ]
  },
  "executed_release_value": "11",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/2",
      "referenced_text": "16",
      "table_header": [
        "",
        "software",
        "other intangible assets"
      ],
      "table_row": [
        "transportation and construction solutions",
        "5",
        "16"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/1",
      "referenced_text": "5",
      "table_header": [
        "",
        "software",
        "other intangible assets"
      ],
      "table_row": [
        "transportation and construction solutions",
        "5",
        "16"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "years",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "16",
        "source_pointer": "/table/3/2",
        "quote": "16"
      },
      {
        "value": "5",
        "source_pointer": "/table/1/1",
        "quote": "5"
      }
    ]
  },
  "executed_release_value": "11",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/2",
      "referenced_text": "16",
      "table_header": [
        "",
        "software",
        "other intangible assets"
      ],
      "table_row": [
        "transportation and construction solutions",
        "5",
        "16"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "5",
      "table_header": [
        "",
        "software",
        "other intangible assets"
      ],
      "table_row": [
        "engineered products and solutions",
        "5",
        "33"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.95 | 0.93 | 0.94 | [state](model-inputs/finqa-train-317-swap-original-A.json) |
| original | B | 0.37 | 0.37 | 0.37 | [state](model-inputs/finqa-train-317-swap-original-B.json) |
| explicit_column | A | 0.96 | 0.96 | 0.96 | [state](model-inputs/finqa-train-317-swap-explicit_column-A.json) |
| explicit_column | B | 0.21 | 0.25 | 0.23 | [state](model-inputs/finqa-train-317-swap-explicit_column-B.json) |

## case-36 / finqa-train:3003

what is the total equity compensation plans approved by security holders

Requested unit: securities. Source page: `HII/2012/page_127.pdf`.

Returned labels: A **supported**, B **supported**. Original display: X=A, Y=B.

Returned rationale: Both add column (a) 3946111 to remaining-available 3608527. X takes column (a) from the total row and Y from the approved-plans row; the not-approved row is nil, so those cells are the same total.

### Source pre-text

[0] equity compensation plan information the following table presents the equity securities available for issuance under our equity compensation plans as of december 31 , 2012 .

[1] equity compensation plan information plan category number of securities to be issued upon exercise of outstanding options , warrants and rights ( 1 ) weighted-average exercise price of outstanding options , warrants and rights ( 2 ) number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column ( a ) ) ( a ) ( b ) ( c ) equity compensation plans approved by security holders 3946111 $ 34.67 3608527 equity compensation plans not approved by security holders ( 3 ) 2014 2014 2014 .

### Source table (indices preserved)

```json
[
  [
    "plan category",
    "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
    "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
    "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
  ],
  [
    "equity compensation plans approved by security holders",
    "3946111",
    "$ 34.67",
    "3608527"
  ],
  [
    "equity compensation plans not approved by security holders ( 3 )",
    "2014",
    "2014",
    "2014"
  ],
  [
    "total",
    "3946111",
    "$ 34.67",
    "3608527"
  ]
]
```

### Source post-text

[0] ( 1 ) includes grants made under the huntington ingalls industries , inc .

[1] 2012 long-term incentive stock plan ( the "2012 plan" ) , which was approved by our stockholders on may 2 , 2012 , and the huntington ingalls industries , inc .

[2] 2011 long-term incentive stock plan ( the "2011 plan" ) , which was approved by the sole stockholder of hii prior to its spin-off from northrop grumman corporation .

[3] of these shares , 1166492 were subject to stock options , 2060138 were subject to outstanding restricted performance stock rights , 641556 were restricted stock rights , and 63033 were stock rights granted under the 2011 plan .

[4] in addition , this number includes 9129 stock rights and 5763 restricted performance stock rights granted under the 2012 plan , assuming target performance achievement .

[5] ( 2 ) this is the weighted average exercise price of the 1166492 outstanding stock options only .

[6] ( 3 ) there are no awards made under plans not approved by security holders .

[7] item 13 .

[8] certain relationships and related transactions , and director independence information as to certain relationships and related transactions and director independence will be incorporated herein by reference to the proxy statement for our 2013 annual meeting of stockholders to be filed within 120 days after the end of the company 2019s fiscal year .

[9] item 14 .

[10] principal accountant fees and services information as to principal accountant fees and services will be incorporated herein by reference to the proxy statement for our 2013 annual meeting of stockholders to be filed within 120 days after the end of the company 2019s fiscal year. .

### Citation arm A

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "securities",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "3946111",
        "source_pointer": "/table/3/1",
        "quote": "3946111"
      },
      {
        "value": "3608527",
        "source_pointer": "/table/3/3",
        "quote": "3608527"
      }
    ]
  },
  "executed_release_value": "7554638",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/1",
      "referenced_text": "3946111",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "total",
        "3946111",
        "$ 34.67",
        "3608527"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/3",
      "referenced_text": "3608527",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "total",
        "3946111",
        "$ 34.67",
        "3608527"
      ]
    }
  ]
}
```

### Citation arm B

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "add",
    "output_unit": "securities",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "3946111",
        "source_pointer": "/table/1/1",
        "quote": "3946111"
      },
      {
        "value": "3608527",
        "source_pointer": "/table/3/3",
        "quote": "3608527"
      }
    ]
  },
  "executed_release_value": "7554638",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "3946111",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "equity compensation plans approved by security holders",
        "3946111",
        "$ 34.67",
        "3608527"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/3",
      "referenced_text": "3608527",
      "table_header": [
        "plan category",
        "number of securities to be issued upon exercise of outstanding options warrants and rights ( 1 ) ( a ) ( b )",
        "weighted-average exercise price of outstanding optionswarrants and rights ( 2 )",
        "number of securities remaining available for future issuance under equity compensation plans ( excluding securitiesreflected in column ( a ) ) ( c )"
      ],
      "table_row": [
        "total",
        "3946111",
        "$ 34.67",
        "3608527"
      ]
    }
  ]
}
```

### Observed calls

| Rendering | Arm | Repeat 0 | Repeat 1 | Mean | Exact input |
|---|---|---:|---:|---:|---|
| original | A | 0.35 | 0.35 | 0.35 | [state](model-inputs/finqa-train-3003-swap-original-A.json) |
| original | B | 0.48 | 0.55 | 0.515 | [state](model-inputs/finqa-train-3003-swap-original-B.json) |
| explicit_column | A | 0.45 | 0.45 | 0.45 | [state](model-inputs/finqa-train-3003-swap-explicit_column-A.json) |
| explicit_column | B | 0.51 | 0.5 | 0.505 | [state](model-inputs/finqa-train-3003-swap-explicit_column-B.json) |

