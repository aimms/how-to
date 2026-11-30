Combine Several DEX Datasets Into One
=====================================

.. meta::
   :description: DEX keeps dataset annotations separate from mapping generation, which is what allows several existing datasets to be merged into a new one at runtime and exported as a single workbook.
   :keywords: DEX, dataset, dex::Dataset, merge datasets, GenerateDatasetMappings, WriteToFile, library, Excel export, mapping cleanup

An application is usually organized around several datasets - one for input, one for the output of each piece of
functionality. As it grows there are many, and eventually an end user needs to work with a **single combined
instance** spanning several of them: everything relevant to one situation in one Excel workbook, in one step.

That is possible because DEX keeps the two things apart. The **annotations** recording which identifier belongs to
which dataset are separate from the **generation of mapping files**. Datasets are therefore not fixed at design
time - a new one can be assembled from existing ones while the model runs.

.. seealso::

   * :doc:`../920/920-dex-one-identifier-per-excel-sheet`: the annotation and generation mechanism this builds on.

The Shape of It
----------------

The merge is three steps plus a cleanup:

#. Select the datasets to combine.
#. Build a new dataset from them, and generate its mapping.
#. Write that mapping to the workbook with :any:`dex::WriteToFile`.
#. Remove the intermediate mapping files the generation produced.

In a worked example project this comes out as one procedure:

.. code-block:: aimms

    Procedure pr_writeSelectedInputDatasetsToExcel {
        Body : {
            ! 1. the datasets to combine
            s_selectedDatasets := data { la_inps, lb_inps };

            ! 2. combine them into a new one
            cd::pr_mergeDatasets( s_selectedDatasets, ep_combined );

            ! 3. one workbook out of the combined dataset
            dex::WriteToFile( "Combined.xlsx", ep_combined );

            ! 4. drop the intermediate mappings
            cd::pr_cleanupMappingsDataset( ep_combined );
        }
    }

Step 4 matters. Generating a dataset mapping leaves files behind, and without the cleanup they accumulate across
runs.

Where the Logic Belongs
------------------------

In the example the merge and cleanup live in their own project library, with the two example datasets each
defined in a small library of its own. That separation is worth copying: the merge logic is generic, depends on
nothing in the datasets it combines, and is reusable across applications - whereas the datasets themselves belong
with the functionality that owns them.

.. note::
   A complete example project, ``MergeDS.zip``, is attached to the
   `source community thread <https://community.aimms.com/>`__. It contains the main model, the merge library, and
   two example libraries each contributing an input dataset.

This generalizes to any application that has grown enough datasets that users need a combined view across some of
them - without merging data by hand or duplicating dataset definitions to express the combination.
