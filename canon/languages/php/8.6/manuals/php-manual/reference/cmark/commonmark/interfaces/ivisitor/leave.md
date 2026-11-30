<!-- Source: PHP Documentation, php/doc-en, reference/cmark/commonmark/interfaces/ivisitor/leave.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CommonMark\Interfaces\IVisitor::leave

Visitation

# Description

    int CommonMark\Interfaces\IVisitor::leave(IVisitable $visitable)

# Parameters

`visitable`  
The current `CommonMark\Interfaces\IVisitable` being exited

# Return Values

Returning `CommonMark\Interfaces\IVisitor::Done` will cause the backing iterator to exit.

Returning `CommonMark\Interfaces\IVisitor::Enter` will reset the backing iterator at entering the current `IVisitable`

Returning `CommonMark\Interfaces\IVisitor::Leave` will reset the backing iterator at exiting the current `IVisitable`

Returning an `IVisitable` will reset the backing iterator at exiting the given `IVisitable`

Returning nothing will allow the backing iterator to continue

# See Also
