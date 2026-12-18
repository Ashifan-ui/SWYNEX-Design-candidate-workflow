// SWYNEX Task 01 — Mongoose schema
// Rules are limited to the supplied task brief and data dictionary.
// No enum constraints are added because the dictionary does not define allowed-value lists.

const mongoose = require("mongoose");

const applicationSchema = new mongoose.Schema(
  {
    application_id: {
      type: String,
      required: true,
      trim: true,
      unique: true  
    },
    role: {
      type: String,
      required: true,
      trim: true
    },
    status: {
      type: String,
      required: true,
      trim: true
    },
    submitted_date: {
      type: Date,
      required: true
    },
    reviewer_role: {
      type: String,
      required: true,
      trim: true
    }
  },
  {
    timestamps: false,
    versionKey: false
  }
);

module.exports = mongoose.model("Application", applicationSchema);
