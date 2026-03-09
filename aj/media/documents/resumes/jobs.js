const handleActive = (row) => {
  const updatedStatus = !row.activation_status;
  let config = {
    headers: {
      Authorization: `Bearer ${localStorage.getItem("access_token")}`,
    },
  };
  setData((prevRows) => 
    prevRows.map((item) =>
      item.code === row.code ? { ...item, activation_status: updatedStatus } : item
    )
  );

  axios
    .put(`${ACTIVATE_JOB}${row.code}/`, { activation_status: updatedStatus }, config)
    .then((response) => {
      // Show success message
      setSnackbarMessage('Job status updated successfully!');
      setOpenSnackbar(true); // Show Snackbar
    })
    .catch((error) => {
      setSnackbarMessage('Failed to update job status.');
      setOpenSnackbar(true); // Show Snackbar in case of error
    });
};
