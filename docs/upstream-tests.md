# Upstream tests

`scripts/port-tests` writes this page. ShellCheck 0.12.0 has 2575 tests: 2568 are ported and 7 aren't.

A ported test has the same name as upstream.

## Not ported

| Test | Reason |
| --- | --- |
| `prop_groupByLink1` in Analytics.hs | Limulus compares neighbours directly. The tests of checkRedirectedNowhere and SC2129 cover it. |
| `prop_groupByLink2` in Analytics.hs | As above. |
| `prop_testRenumbering` in CFG.hs | The graph is built with its steps in order, so there's no renumbering. |
| `prop_testRenumberTopologically` in CFG.hs | The graph is built with its steps in order, so there's no renumbering. |
| `prop_testRemoveStructural` in CFG.hs | Collapsing steps works on another data structure. The tests of the checks cover it. |
| `prop_CustomTestsWork` in Checks/Custom.hs | It's the constant True. |
| `prop_pstreeSumsCorrectly` in Fixer.hs | Limulus sums the shifts without a tree of prefix sums. |

## Ported

| ShellCheck | Tests | Limulus |
| --- | ---: | --- |
| ASTLib.hs | 61 | [shell/ast_tests.blood](../packages/shell/ast_tests.blood) |
| Analytics.hs | 35 | [checks/arithmetic_tests.blood](../packages/checks/arithmetic_tests.blood) |
| Analytics.hs | 93 | [checks/assignments_tests.blood](../packages/checks/assignments_tests.blood) |
| Analytics.hs | 96 | [checks/commands_tests.blood](../packages/checks/commands_tests.blood) |
| Analytics.hs | 223 | [checks/conditions_tests.blood](../packages/checks/conditions_tests.blood) |
| Analytics.hs | 3 | [checks/dialects_tests.blood](../packages/checks/dialects_tests.blood) |
| Analytics.hs | 118 | [checks/errors_tests.blood](../packages/checks/errors_tests.blood) |
| Analytics.hs | 28 | [checks/expansions_tests.blood](../packages/checks/expansions_tests.blood) |
| Analytics.hs | 59 | [checks/functions_tests.blood](../packages/checks/functions_tests.blood) |
| Analytics.hs | 46 | [checks/loops_tests.blood](../packages/checks/loops_tests.blood) |
| Analytics.hs | 43 | [checks/names_tests.blood](../packages/checks/names_tests.blood) |
| Analytics.hs | 9 | [checks/patterns_tests.blood](../packages/checks/patterns_tests.blood) |
| Analytics.hs | 52 | [checks/pipes_tests.blood](../packages/checks/pipes_tests.blood) |
| Analytics.hs | 122 | [checks/quoting_tests.blood](../packages/checks/quoting_tests.blood) |
| Analytics.hs | 67 | [checks/redirections_tests.blood](../packages/checks/redirections_tests.blood) |
| Analytics.hs | 1 | [checks/registry_tests.blood](../packages/checks/registry_tests.blood) |
| Analytics.hs | 22 | [checks/shebang_tests.blood](../packages/checks/shebang_tests.blood) |
| Analytics.hs | 110 | [checks/splitting_tests.blood](../packages/checks/splitting_tests.blood) |
| Analytics.hs | 168 | [checks/variables_tests.blood](../packages/checks/variables_tests.blood) |
| Analytics.hs | 2 | [formats/fixes_tests.blood](../packages/formats/fixes_tests.blood) |
| AnalyzerLib.hs | 15 | [analysis/script_tests.blood](../packages/analysis/script_tests.blood) |
| Checker.hs | 112 | [limulus/limulus_tests.blood](../packages/limulus/limulus_tests.blood) |
| Checks/Commands.hs | 68 | [checks/command_files_tests.blood](../packages/checks/command_files_tests.blood) |
| Checks/Commands.hs | 35 | [checks/command_find_tests.blood](../packages/checks/command_find_tests.blood) |
| Checks/Commands.hs | 73 | [checks/command_grep_tests.blood](../packages/checks/command_grep_tests.blood) |
| Checks/Commands.hs | 57 | [checks/command_output_tests.blood](../packages/checks/command_output_tests.blood) |
| Checks/Commands.hs | 120 | [checks/command_run_tests.blood](../packages/checks/command_run_tests.blood) |
| Checks/Commands.hs | 78 | [checks/command_variables_tests.blood](../packages/checks/command_variables_tests.blood) |
| Checks/Commands.hs | 1 | [checks/registry_tests.blood](../packages/checks/registry_tests.blood) |
| Checks/Commands.hs | 22 | [shell/ast_tests.blood](../packages/shell/ast_tests.blood) |
| Checks/ShellSupport.hs | 10 | [checks/assignments_tests.blood](../packages/checks/assignments_tests.blood) |
| Checks/ShellSupport.hs | 187 | [checks/dialects_tests.blood](../packages/checks/dialects_tests.blood) |
| EditorConfig.hs | 60 | [editorconfig/editorconfig_tests.blood](../packages/editorconfig/editorconfig_tests.blood) |
| Fixer.hs | 20 | [formats/fixes_tests.blood](../packages/formats/fixes_tests.blood) |
| Formatter/Diff.hs | 7 | [formats/diff_tests.blood](../packages/formats/diff_tests.blood) |
| Parser.hs | 345 | [shell/parser_tests.blood](../packages/shell/parser_tests.blood) |
