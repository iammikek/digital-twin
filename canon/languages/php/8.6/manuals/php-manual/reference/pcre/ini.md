<!-- Source: PHP Documentation, php/doc-en, reference/pcre/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [pcre.backtrack_limit](#ini.pcre.backtrack-limit) | "1000000" | `INI_ALL` |  |
| [pcre.recursion_limit](#ini.pcre.recursion-limit) | "100000" | `INI_ALL` |  |
| [pcre.jit](#ini.pcre.jit) | "1" | `INI_ALL` |  |

PCRE Configuration Options

`pcre.backtrack_limit` `int`  
PCRE's backtracking limit. Defaults to 100000 for PHP \< 5.3.7.

`pcre.recursion_limit` `int`  
PCRE's recursion limit. Please note that if you set this value to a high number you may consume all the available process stack and eventually crash PHP (due to reaching the stack size limit imposed by the Operating System).

`pcre.jit` `bool`  
Whether PCRE's just-in-time compilation is going to be used.
