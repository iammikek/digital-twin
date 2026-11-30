<!-- Source: PHP Documentation, php/doc-en, reference/cmark/commonmark/interfaces/ivisitor/enter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CommonMark\Interfaces\IVisitor::enter

Visitation

# Description

    int CommonMark\Interfaces\IVisitor::enter(IVisitable $visitable)

# Parameters

`visitable`  
The current `CommonMark\Interfaces\IVisitable` being entered

# Return Values

Returning `CommonMark\Interfaces\IVisitor::Done` will cause the backing iterator to exit.

Returning `CommonMark\Interfaces\IVisitor::Enter` will reset the backing iterator at entering the current `IVisitable`

Returning `CommonMark\Interfaces\IVisitor::Leave` will reset the backing iterator at exiting the current `IVisitable`

Returning an `IVisitable` will reset the backing iterator at entering the given `IVisitable`

Returning nothing will allow the backing iterator to continue

# See Also
