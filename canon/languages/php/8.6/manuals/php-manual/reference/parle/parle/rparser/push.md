<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/rparser/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\RParser::push

Add a grammar rule

# Description

    int Parle\RParser::push(string $name, string $rule)

Push a grammar rule. The production id returned can be used later in the parsing process to identify the rule matched.

# Parameters

`name`  
Rule name.

`rule`  
The rule to be added. The syntax is Bison compatible.

# Return Values

Returns `int` representing the rule index.
