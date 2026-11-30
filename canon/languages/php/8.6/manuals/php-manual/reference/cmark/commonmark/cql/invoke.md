<!-- Source: PHP Documentation, php/doc-en, reference/cmark/commonmark/cql/invoke.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CommonMark\CQL::\_\_invoke

CQL Execution

# Description

    CommonMark\CQL::__invoke(CommonMark\Node $root, callable $handler)

Shall invoke the current CQL function on the given `root`, executing the given `handler` on entry to a `CommonMark\Node`

# Parameters

`root`  
the root node of a tree

`handler`  
should have the prototype:

    bool handler(CommonMark\Node $root, CommonMark\Node $entering)

Should `handler` fail to return (void), or return `null`, CQL will continue executing, Should the handler return a truthy value, CQL will continue executing., Should the handler return a falsy value, CQL will stop executing
