Why a Set's Element Order Changes Unexpectedly
==============================================

.. meta::
   :description: A hard-coded quoted element anywhere in the model text makes AIMMS aware of it at compile time, which can shift it earlier in a set read from data later; OrderBy user, a subset of Integers, or StringToElement each remove the effect.
   :keywords: set order, element order, quoted element, compile time, StringToElement, OrderBy user, Integers, Excel import, element space

A set's elements are ordered by the sequence in which they are first added, which is what makes an Excel import
arrive in spreadsheet order. Until it does not - and the cause is somewhere else in the model entirely.

.. seealso::

   * `The OrderBy attribute <https://documentation.aimms.com/language-reference/non-procedural-language-components/set-declaration/set-declaration-and-attributes.html#the-orderby-attribute>`__,
     which also covers the root-set element-space behavior behind a related symptom.

The Cause
----------

A hard-coded quoted element anywhere in the model text - ``ep_choice := 'elem1';`` or
``p_value('elem2') := 3;`` - makes AIMMS aware of that element at **compile time**.

When data is read into the set later, that element already exists, so it keeps the position it was given at compile
time rather than the position it occupies in the source. An element sitting halfway down a spreadsheet column can
end up first in the set.

The consequence is quiet and confusing: an imported parameter's rows or columns no longer line up with the
spreadsheet they came from, and nothing in the reading code accounts for it.

Three Ways to Take Control
---------------------------

**``OrderBy: user``** makes the order follow the sequence in which elements are assigned or read, regardless of
whether any of them is also referenced by a quoted literal elsewhere.

**A subset of ``Integers``** sidesteps the mechanism entirely where the elements are inherently numeric, because
integer subsets order numerically rather than by when the element became known.

**:any:`StringToElement` instead of a quoted literal** moves the lookup from compile time to execution time:

.. code-block:: aimms

    ep_choice := StringToElement( s_elements, 'elem1' );

AIMMS no longer pre-knows the element purely from the model text, so the side effect does not arise. Many
experienced AIMMS developers treat this as the default way to write such a reference.

Which to Choose
----------------

``StringToElement`` addresses the cause and is the one to reach for when the quoted references are few and
identifiable.

``OrderBy: user`` addresses the symptom and is more robust in a large model, because it holds regardless of a
quoted literal being added later by someone who has never heard of this behavior.

Where the elements are numeric, the ``Integers`` subset is better than either - see
:doc:`../935/935-looping-a-set-in-reverse` for a related reason to prefer it.
