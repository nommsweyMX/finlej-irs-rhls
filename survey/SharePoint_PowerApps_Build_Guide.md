# IRS | Red Hat Enablement Skills Survey — SharePoint / Power Apps Build Guide

## What this kit delivers

The Excel workbook is a complete fillable survey and a working data model. The recommended online version is a Power Apps canvas app embedded in a modern SharePoint page, backed by normalized SharePoint Lists and a Power Automate submission flow.

A conventional Microsoft Form is the wrong front end for this questionnaire. There are 211 skill-level records across ten technology tracks. A flat form would be long, ugly, and error-prone. Power Apps can show the ten tracks as large cards, then display only the skills in the tracks the respondent selected.

## Files

- `IRS_Red_Hat_Enablement_Skills_Survey.xlsx` — fillable Excel survey, dashboard, normalized export, and embedded build map.
- `IRS_Red_Hat_Skill_Catalog.csv` — 211-row catalog for the SharePoint catalog list.
- `SharePoint_List_Schema.csv` — column-by-column list design.
- `PowerAutomate_Submission_Email.html` — branded email body template.

## Recommended architecture

1. **SharePoint modern page** — host the app and participant instructions.
2. **Power Apps canvas app** — profile, responsibility cards, track cards, filtered skill gallery, priorities, review.
3. **SharePoint Lists** — one submission header plus child rating and priority rows.
4. **Power Automate** — builds a summary, sends email, and updates submission status.

## Build sequence

### 1. Create the SharePoint Lists

Create:

- `RH_Skills_Catalog`
- `RH_Skills_Submissions`
- `RH_Skills_Ratings`
- `RH_Skills_Priorities`

Use `SharePoint_List_Schema.csv` for the field definitions. Import `IRS_Red_Hat_Skill_Catalog.csv` into `RH_Skills_Catalog`.

### 2. Create the canvas app

Use a tablet-width responsive canvas app. Keep the visual language consistent with the workbook:

- Government navy / charcoal headers
- Red accent bar
- IBM-style blue controls
- Light-blue editable fields
- Large track cards and limited prose
- A persistent progress indicator

Suggested screens:

1. `scrWelcomeProfile`
2. `scrRoleWork`
3. `scrTechTracks`
4. `scrSkillRating`
5. `scrPriorities`
6. `scrReviewSubmit`

### 3. App collections

```powerfx
ClearCollect(
    colSkills,
    SortByColumns(
        Filter(RH_Skills_Catalog, Active = true),
        "TrackCode",
        SortOrder.Ascending,
        "DisplayOrder",
        SortOrder.Ascending
    )
);
Clear(colSelectedTracks);
Clear(colRatings);
Clear(colPriorities);
```

For the skill gallery:

```powerfx
Filter(
    colSkills,
    TrackShort in colSelectedTracks.TrackShort
)
```

When a respondent changes a rating, write or update a local collection row rather than patching SharePoint on every click.

### 4. Submit pattern

```powerfx
Set(
    varSubmission,
    Patch(
        RH_Skills_Submissions,
        Defaults(RH_Skills_Submissions),
        {
            Title: Text(Now(), "yyyymmdd-hhmmss") & "-" & User().Email,
            ResponseID: Text(Now(), "yyyymmdd-hhmmss") & "-" & User().Email,
            RespondentName: User().FullName,
            WorkEmail: User().Email,
            Team: txtTeam.Text,
            PrimaryRole: ddPrimaryRole.Selected.Value,
            AdditionalRoles: txtAdditionalRoles.Text,
            Experience: ddExperience.Selected.Value,
            ResponsibilityLevel: ddResponsibility.Selected.Value,
            Manager: txtManager.Text,
            SubmittedAt: Now(),
            Status: {Value: "Submitted"},
            Comments: txtComments.Text
        }
    )
);

ForAll(
    Filter(colRatings, !IsBlank(Target)),
    Patch(
        RH_Skills_Ratings,
        Defaults(RH_Skills_Ratings),
        {
            Title: varSubmission.ResponseID & "-" & TrackCode & "-" & Text(DisplayOrder),
            Submission: {
                Id: varSubmission.ID,
                Value: varSubmission.Title
            },
            TrackCode: TrackCode,
            TechnologyArea: TechnologyArea,
            Skill: Skill,
            Current: Current,
            Target: Target,
            Gap: Target - Current,
            NeedBy: {Value: NeedBy},
            PriorityRank: PriorityRank,
            Outcome: Outcome,
            TrackStatus: {Value: TrackStatus}
        }
    )
);

ForAll(
    colPriorities,
    Patch(
        RH_Skills_Priorities,
        Defaults(RH_Skills_Priorities),
        {
            Title: varSubmission.ResponseID & "-P" & Text(Rank),
            Submission: {
                Id: varSubmission.ID,
                Value: varSubmission.Title
            },
            Rank: Rank,
            TechnologyArea: {Value: TechnologyArea},
            Skill: Skill,
            NeedBy: {Value: NeedBy},
            RequiredOutcome: RequiredOutcome
        }
    )
);

PA_SendSkillsSurvey.Run(varSubmission.ID);
Navigate(scrConfirmation);
```

Choice and lookup syntax can vary slightly with the app-generated data cards. Test the exact record shape in the destination tenant before production.

### 5. Power Automate flow

Recommended flow name: `PA_SendSkillsSurvey`

1. Trigger from Power Apps (V2), accepting `SubmissionID`.
2. Get the submission item.
3. Get rating rows filtered by the submission lookup ID.
4. Get priority rows filtered by the submission lookup ID.
5. Build an HTML summary:
   - respondent and team
   - top five priorities
   - selected tracks
   - rated-skill count
   - largest proficiency gaps
6. Send an email (V2) to:
   - the enablement-results mailbox
   - the respondent
   - optionally the manager
7. Update the submission Status to `Email sent`.
8. In the error branch, update Status to `Error` and notify the list owner.

## Required validation

Block submission until:

- respondent name, email, team, primary role, experience, and responsibility level are present
- at least one technology track is selected
- at least one skill has a target rating
- all five priority rows contain a skill and required outcome
- no more than four enablement formats are selected

## Access and privacy

Use standard IRS internal-access rules for the target site. Respondents should be able to add their own response; the enablement team should be able to read all responses. The application should repeat that this is not an employee performance evaluation.

## Source wording to verify

The supplied questionnaire contains the phrase **“Red Hat Device Edge or Microsoft.”** It was retained as supplied. Confirm whether **“MicroShift”** was intended before publishing the production catalog.
