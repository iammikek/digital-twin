<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobserver/update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObserver::update

Receive update from subject

# Description

    void SplObserver::update(SplSubject $subject)

This method is called when any `SplSubject` to which the observer is attached calls SplSubject::notify.

# Parameters

`subject`  
The `SplSubject` notifying the observer of an update.

# Return Values
